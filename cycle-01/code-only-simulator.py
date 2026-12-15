"""不用實體板子，在電腦上模擬 LAB01 / LAB01b / LAB02。

用法（在 cycle-01 資料夾執行）：
    python3 code-only-simulator.py lab01-blink.py
    python3 code-only-simulator.py lab01b-nonblocking.py
    python3 code-only-simulator.py lab02-rgb.py

原理：注入假的 machine 模組（Pin / PWM 只印出狀態變化），
並把 time.sleep 加速，讓 while True 的韌體迴圈跑幾秒就自動停止。
這只能驗證程式邏輯與狀態變化，不能驗證接線、電壓與真實時序。
"""

import sys
import time as real_time
import types

RUN_SECONDS = 3.0  # 模擬執行秒數（真實時間）
SPEEDUP = 5.0      # sleep 加速倍率


class FakePin:
    OUT = 1
    IN = 0
    PULL_UP = 2
    PULL_DOWN = 3

    def __init__(self, pin, mode=None, pull=None):
        self.pin = pin
        self._value = 0
        print(f"[sim] Pin({pin}, mode={mode}) 建立")

    def value(self, v=None):
        if v is None:
            return self._value
        if v != self._value:
            self._value = v
            print(f"[sim] GPIO{self.pin} -> {'HIGH (亮)' if v else 'LOW (滅)'}")
        return None

    def on(self):
        self.value(1)

    def off(self):
        self.value(0)


class FakePWM:
    def __init__(self, pin, freq=1000, duty=0):
        self.pin = pin.pin if isinstance(pin, FakePin) else pin
        self._freq = freq
        self._duty = duty
        print(f"[sim] PWM(GPIO{self.pin}, freq={freq}, duty={duty}) 建立")

    def duty(self, d=None):
        if d is None:
            return self._duty
        if d != self._duty:
            self._duty = d
            print(f"[sim] PWM GPIO{self.pin} duty -> {d}/1023 ({d / 1023:.0%})")
        return None

    def freq(self, f=None):
        if f is None:
            return self._freq
        self._freq = f
        return None


def make_machine_module():
    machine = types.ModuleType("machine")
    machine.Pin = FakePin
    machine.PWM = FakePWM
    return machine


def make_time_module(start):
    """假的 time：ticks_ms 用真實時間，sleep 加速並在超時後中斷迴圈。"""
    t = types.ModuleType("time")

    def check_timeout():
        if real_time.time() - start > RUN_SECONDS:
            raise KeyboardInterrupt("模擬時間到")

    def sleep(seconds):
        check_timeout()
        real_time.sleep(seconds / SPEEDUP)

    def sleep_ms(ms):
        check_timeout()
        real_time.sleep(ms / 1000 / SPEEDUP)

    def ticks_ms():
        return int((real_time.time() - start) * 1000)

    def ticks_diff(a, b):
        return a - b

    t.sleep = sleep
    t.sleep_ms = sleep_ms
    t.ticks_ms = ticks_ms
    t.ticks_diff = ticks_diff
    return t


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        code = f.read()

    start = real_time.time()
    sys.modules["machine"] = make_machine_module()
    sys.modules["time"] = make_time_module(start)

    print(f"=== 模擬執行 {path}（約 {RUN_SECONDS:.0f} 秒後自動停止）===")
    try:
        exec(compile(code, path, "exec"), {"__name__": "__main__"})
    except KeyboardInterrupt:
        print("=== 模擬結束 ===")


if __name__ == "__main__":
    main()
