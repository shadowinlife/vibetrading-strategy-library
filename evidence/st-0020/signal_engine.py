"""st-0020 MA250 指数年线择时 — 忠实规则实现（两个变体，参数化）。

主规则（Q-Code 3 日确认状态机，confirm_days=3）：
  MA250(t) = mean(close_{t-249..t})，250 个交易日简单平均。
  入场：t-2、t-1、t 三日收盘价全部高于各自当日 MA250 → 次日开盘 100% 做多。
  出场：连续三日收盘价全部低于各自当日 MA250 → 次日开盘 100% 现金。
  暖机期 MA250 未定义 → 持现金（目标 0）。

实测引用变体（无确认 1 日穿越，confirm_days=1）：
  当日收盘 > MA250 → 持有 100%；当日收盘 < MA250 → 现金 0%。
  即 zpyztech/雪球实测的"收盘穿越、次日执行"版本。confirm_days=1 时
  本状态机退化为该纯状态规则（严格不等号；收盘恰等于 MA250 时维持前态，
  浮点下概率为零）。

执行时序：VT 日线引擎内置 1 bar 延迟——bar t 收盘计算的目标在 t+1 开盘成交
（backtest/signal_timing.py），与条目"收盘确认、次日开盘执行"逐字一致，
此处不手动 shift。只做多、二值 100%/0%、无杠杆、无盘中止损。

状态机语义：持仓中仅当 exit_ok 触发才清仓；空仓中仅当 entry_ok 触发才建仓；
两者都不触发则维持前态（3 日确认的"确认中"状态由此自然表达）。
"""
import numpy as np
import pandas as pd


class SignalEngine:
    def __init__(self, ma_window: int = 250, confirm_days: int = 3):
        self.ma_window = int(ma_window)
        self.confirm_days = int(confirm_days)

    def generate(self, data_map):
        targets = {}
        n = self.confirm_days
        for code, df in data_map.items():
            close = df["close"].astype(float)
            ma = close.rolling(self.ma_window, min_periods=self.ma_window).mean()

            above = (close > ma).astype(float)  # MA 未定义(NaN)时比较为 False
            below = (close < ma).astype(float)
            # 连续 n 日全部高于/低于：滚动和 == n（暖机期不足 n 日 → NaN → False）
            entry_ok = (above.rolling(n, min_periods=n).sum() == n).to_numpy()
            exit_ok = (below.rolling(n, min_periods=n).sum() == n).to_numpy()

            state = np.zeros(len(close), dtype=float)
            holding = False
            for i in range(len(close)):
                if holding and exit_ok[i]:
                    holding = False
                elif not holding and entry_ok[i]:
                    holding = True
                state[i] = 1.0 if holding else 0.0

            targets[code] = pd.Series(state, index=df.index, name=code)
        return targets