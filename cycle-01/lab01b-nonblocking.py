# LAB01b 變體：非阻塞閃爍（銜接智慧開關）
# 板子：ESP32-S2 mini（LOLIN S2 Mini），內建藍色 LED 在 GPIO15
#
# 為什麼要做這個變體：
# LAB01 用 time.sleep(0.5) 閃爍，睡覺的 0.5 秒裡 CPU 什麼都不能做，
# 就像 Java 裡 Thread.sleep() 把那條 thread 卡住。
# 智慧開關之後要「一邊維持狀態、一邊隨時回應按鈕/網路指令」，
# 所以韌體常用非阻塞寫法：不睡覺，每圈 loop 檢查「時間到了沒」，
# 到了才切換狀態，沒到就繼續做別的事。
#
# 執行方式：先跑通 LAB01，再用 Thonny 開這支按 Run。
# 預期結果：LED 一樣每 0.5 秒亮滅，Shell 只在狀態改變時印一行。
from machine import Pin
import time

LED_PIN = 15
led = Pin(LED_PIN, Pin.OUT)

INTERVAL_MS = 500  # 閃爍間隔，改成 200 或 1000 看看差別

state = 0  # 0 = 滅，1 = 亮；這就是智慧開關的「開關狀態」雛形
last_toggle = time.ticks_ms()

print("LAB01b 開始：非阻塞閃爍")

while True:
    now = time.ticks_ms()
    # ticks_diff 處理計數器溢位，不要自己用 now - last_toggle 相減
    if time.ticks_diff(now, last_toggle) >= INTERVAL_MS:
        last_toggle = now
        state = 1 - state  # 0->1、1->0，狀態翻轉
        led.value(state)
        print("LED", "ON" if state else "OFF")
    # 這裡之後可以放按鈕檢查、WiFi 處理，loop 不會被卡住
    time.sleep_ms(1)  # 只讓出 1ms，避免空轉吃滿 CPU
