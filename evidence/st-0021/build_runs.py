"""st-0021 构建 VT 回测 run 目录并执行（runner roots 缺陷 workaround，已验证）。

三个 run（成本敏感性）：
  base     佣金 0.03%（最低 ¥5）+ 印花税 0.1% 卖出 + 过户费 0.001% + 滑点 0.1%/边
           （entry 代码口径；印花税 2023-08-28 后实际减半至 0.05%，全程 0.1% 偏保守）
  zerocost 零成本下界（commission/stamp/transfer/slippage=0, multiplier=0）
  stress   base + extra_slippage_bps=20（滑点 0.1%→0.3%/边，微盘冲击成本压力）

执行语义：position_adjustment=rebalance + rebalance_mask=全部交易日（显式 ISO 列表），
引擎内置 1 bar 延迟 → 信号日收盘目标、次日开盘成交；逐日 re-pin（卖非目标、买目标）。
数据：frozen_data_manifest（hfq 总收益口径，见 fetch_data.py），运行时不联网。
基准：frozen benchmark_input 000300.SH（价格指数，价格口径，与策略 hfq 总收益口径
差异已在 README 声明；同口径 EW 宇宙基准在 analysis.py 计算）。

运行：VT venv python；cwd=agent；workaround：
  import backtest.runner as R
  R.roots = FileRoots.from_config(get_env_config().api)   # d4223c9 回归：_execute_stages 引用全局 roots
  R.main(Path(run_dir))
用法：python build_runs.py base [zerocost stress ...]
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pandas as pd

RUNS = Path(os.environ.get("ST0021_RUNS", str(Path.home() / ".vibe-trading/runs/lib-st0021")))
WORK = RUNS / "work"
FROZEN = RUNS / "frozen"
EVIDENCE = Path(__file__).resolve().parent
PY = "/Users/mgong/LegoNanoBot/Vibe-Trading-wt/mymain-boot/.venv/bin/python"
AGENT = "/Users/mgong/LegoNanoBot/Vibe-Trading-wt/mymain-boot/agent"

START = "2010-01-01"
END = "2026-12-03"
INITIAL_CASH = 1_000_000

BASE_COSTS = {
    "commission_rate": 0.0003,   # 0.03% 双边（entry 代码口径）
    "commission_min": 5.0,       # 最低 ¥5
    "stamp_tax": 0.001,          # 0.1% 卖出单边（entry 代码口径，保守）
    "transfer_fee": 0.00001,     # 过户费 0.001% 双边（引擎默认）
    "slippage": 0.001,           # 0.1%/边 基础滑点假设
}
COSTS = {
    "base": dict(BASE_COSTS),
    "zerocost": {"commission_rate": 0.0, "commission_min": 0.0, "stamp_tax": 0.0,
                 "transfer_fee": 0.0, "slippage": 0.0, "execution_cost_multiplier": 0.0},
    "stress": {**BASE_COSTS, "extra_slippage_bps": 20.0},
}

RUNNER_CODE = """
import sys
from pathlib import Path
from src.config.accessor import get_env_config
from src.tools.path_utils import FileRoots
import backtest.runner as R
R.roots = FileRoots.from_config(get_env_config().api)
R.main(Path(sys.argv[1]))
"""


def mask_dates():
    panel = pd.read_pickle(WORK / "panel.pkl")[["trade_date"]]
    return sorted(panel["trade_date"].dt.strftime("%Y-%m-%d").unique().tolist())


def build_run(name, codes, mask):
    run_dir = RUNS / name
    (run_dir / "code").mkdir(parents=True, exist_ok=True)
    config = {
        "interval": "1D",
        "engine": "daily",
        "initial_cash": INITIAL_CASH,
        "source": "clickhouse",
        "codes": codes,
        "start_date": START,
        "end_date": END,
        "position_adjustment": "rebalance",
        "rebalance_mask": mask,
        "benchmark": "auto",
        "frozen_data_manifest": str(FROZEN / "manifest.json"),
        **COSTS[name],
    }
    (run_dir / "config.json").write_text(json.dumps(config, ensure_ascii=False, indent=1))
    shutil.copy(EVIDENCE / "signal_engine.py", run_dir / "code" / "signal_engine.py")
    shutil.copy(run_dir / "config.json", EVIDENCE / f"config-{name}.json")
    return run_dir


def execute(name, run_dir):
    env = {**os.environ}
    log = WORK / f"log_{name}.txt"
    with open(log, "w") as f:
        proc = subprocess.run([PY, "-c", RUNNER_CODE, str(run_dir)],
                              cwd=AGENT, env=env, stdout=f,
                              stderr=subprocess.STDOUT, timeout=3600)
    tail = log.read_text()[-2000:]
    print(f"RUN {name} rc={proc.returncode}\n{tail}", flush=True)
    if proc.returncode != 0:
        raise RuntimeError(f"run {name} failed rc={proc.returncode}")
    art = run_dir / "artifacts"
    for fname in ("metrics.csv", "equity.csv", "trades.csv"):
        shutil.copy(art / fname, EVIDENCE / f"{fname[:-4]}-{name}.csv")
    shutil.copy(art / "metrics.csv", WORK / f"metrics_{name}.csv")


def main():
    names = sys.argv[1:] or ["base"]
    pools = json.loads((WORK / "pools.json").read_text())
    codes = pools["codes"]
    mask = mask_dates()
    print(f"codes={len(codes)} mask_dates={len(mask)}", flush=True)
    for name in names:
        run_dir = build_run(name, codes, mask)
        execute(name, run_dir)
    print("ALL_RUNS_OK", flush=True)


if __name__ == "__main__":
    main()
