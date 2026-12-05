"""st-0015 VT portfolio run builder (bounded daily approximation).

Reads signals.csv (from build_signals.py), schedules equal-weight cohorts under
the strategy's flat-only rule (仅空仓时开仓), and emits a VT daily run whose
SignalEngine replays literal decision-bar targets. The VT engine fills a
bar-close target at the NEXT bar open (built-in 1-bar delay), so:
  entry decision bar D-1  -> fill at D open (the strategy's 09:30 low-open buy)
  hold_bars=1: exit decision bar D   -> fill at D+1 open  (LOWER timing bound)
  hold_bars=2: exit decision bar D+1 -> fill at D+2 open  (holds through D+1)
The true strategy exits D+1 11:28/14:50 (intraday, NOT reproducible on daily);
the event study's D+1 close sits between these two engine-fillable bounds.
Limit-up hold-until-open is NOT implemented here (fixed hold); the engine still
blocks limit-down/suspended exits natively (T+1, price band, lot rounding).
"""
import json
import os
import subprocess
from pathlib import Path

import pandas as pd

DATA = Path(os.environ.get("ST0015_DATA", "/var/folders/1y/6fl87z5s1cdg4y564gbxsp2h0000gp/T/opencode/st0015-work/data"))
EV = Path("/Users/mgong/LegoNanoBot/vibetrading-strategy-library/evidence/st-0015")
RUNS = Path.home() / ".vibe-trading" / "runs"
AGENT = Path("/Users/mgong/LegoNanoBot/Vibe-Trading-wt/mymain-boot/agent")
PY = "/Users/mgong/LegoNanoBot/Vibe-Trading-wt/mymain-boot/.venv/bin/python"
EVAL_START, EVAL_END = "2016-01-01", "2026-12-03"

ENGINE_TMPL = '''"""st-0015 bounded daily portfolio replay (hold_bars=@HB@).

EVENTS maps code -> literal ((decision-bar-date, target-weight), ...) computed
outside the engine from real CH daily data under the flat-only equal-weight
rule. The engine's 1-bar delay fills each decision at the NEXT bar open.
Entry decision D-1 -> D open buy; exit is implicit (target returns to 0).
This is a BOUNDED DAILY APPROXIMATION: the D+1 11:28/14:50 intraday exit and
limit-up hold-until-open are not reproducible; see evidence README.
"""
import pandas as pd

EVENTS = @EVENTS@


class SignalEngine:
    def generate(self, data_map):
        targets = {}
        for code, df in data_map.items():
            idx = df.index
            if code in EVENTS:
                ev = EVENTS[code]
                dates = pd.DatetimeIndex([pd.Timestamp(d) for d, w in ev])
                vals = [w for d, w in ev]
                s = pd.Series(vals, index=dates, name=code).reindex(idx, fill_value=0.0)
            else:
                s = pd.Series(0.0, index=idx, name=code)
            targets[code] = s
        return targets
'''


def main():
    cal = pd.read_csv(DATA / "calendar.csv.gz", compression="gzip")
    dates = pd.to_datetime(cal["cal_date"], format="%Y%m%d").sort_values().reset_index(drop=True)
    ordinal = {d: i for i, d in enumerate(dates)}
    sig = pd.read_csv(EV / "signals.csv", parse_dates=["trade_date"])
    sig = sig[(sig["trade_date"] >= EVAL_START) & (sig["trade_date"] <= EVAL_END)]
    days = sorted(sig["trade_date"].unique())

    for hb in (1, 2):
        # flat-only cohort scheduling
        free_ord = -1
        ev_by_code = {}
        taken_codes = set()
        cohorts = []
        for D in days:
            D = pd.Timestamp(D)
            o = ordinal.get(D)
            if o is None or o < free_ord:
                continue
            cohort = sig[sig["trade_date"] == D]
            n = len(cohort)
            if n == 0:
                continue
            w = 1.0 / n
            entry_dec = dates[o - 1]  # D-1
            for code in cohort["ts_code"]:
                lst = ev_by_code.setdefault(code, [])
                lst.append((entry_dec.strftime("%Y-%m-%d"), round(w, 8)))
                if hb == 2:
                    lst.append((D.strftime("%Y-%m-%d"), round(w, 8)))
                taken_codes.add(code)
            cohorts.append({"entry": D.strftime("%Y-%m-%d"), "n": n, "weight": round(w, 6)})
            free_ord = o + hb  # next entry allowed at exit-fill bar
        EVENTS = {code: tuple(sorted(lst)) for code, lst in ev_by_code.items()}
        n_events = sum(len(v) for v in EVENTS.values())
        variant = f"d{hb}open"
        run = RUNS / f"lib-st0015-{variant}"
        (run / "code").mkdir(parents=True, exist_ok=True)
        engine_src = ENGINE_TMPL.replace("@HB@", str(hb)).replace("@EVENTS@", repr(EVENTS))
        (run / "code" / "signal_engine.py").write_text(engine_src, encoding="utf-8")
        config = {
            "interval": "1D", "engine": "daily", "initial_cash": 1000000,
            "source": "local", "codes": sorted(taken_codes),
            "start_date": "2015-12-01", "end_date": EVAL_END,
            "evaluation_start_date": EVAL_START,
            "position_adjustment": "hold",
            "commission_rate": 0.00025, "commission_min": 5.0,
            "stamp_tax": 0.0005, "transfer_fee": 1e-05, "slippage": 0.001,
        }
        (run / "config.json").write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")
        (EV / f"config-{variant}.json").write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")
        (EV / f"signal_engine-{variant}.py").write_text(engine_src, encoding="utf-8")
        manifest = {"variant": variant, "hold_bars": hb, "n_cohorts": len(cohorts),
                    "n_codes": len(taken_codes), "n_events": n_events, "cohorts": cohorts}
        (EV / f"vt_schedule-{variant}.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"built {variant}: codes={len(taken_codes)} cohorts={len(cohorts)} events={n_events} run={run}")


if __name__ == "__main__":
    main()
