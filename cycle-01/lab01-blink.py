# LAB01 閃爍內建 LED
# 板子：ESP32-S2 mini（LOLIN S2 Mini）
# 內建藍色 LED 在 GPIO15，HIGH = 亮，LOW = 滅
# 執行方式：用 Thonny 開啟，選擇 MicroPython (ESP32)，按 Run，
# 或存成 main.py 上傳到板子，重開機後會自動執行
from machine import Pin
import time

LED_PIN = 15  # 內建 LED，LOLIN S2 Mini 的 LED_BUILTIN
led = Pin(LED_PIN, Pin.OUT)

print("LAB01 開始：內建 LED 閃爍")

while True:
    led.value(1)  # 亮
    print("LED ON")
    time.sleep(0.5)
    led.value(0)  # 滅
    print("LED OFF")
    time.sleep(0.5)
