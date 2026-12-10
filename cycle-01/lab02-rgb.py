# LAB02 閃爍彩色 LED（RGB LED 模組）
# 板子：ESP32-S2 mini（LOLIN S2 Mini）
# 教具的 RGB LED 模組有 R、G、B 三隻腳，分別接三個 GPIO，用 PWM 調顏色
# 下面的腳位是範例，請對照書上的接線圖調整：
#   R -> GPIO 1，G -> GPIO 2，B -> GPIO 3
#   模組的 GND 接板子的 GND，VCC 接 3V3
# 若你的模組是共陽極（common anode），把 duty 的 0 和 1023 對調，
# 或把 set_color 裡的 1023 - duty 改成 duty 即可
from machine import Pin, PWM
import time

# 範例腳位，請對照書上接線圖修改
R_PIN = 1
G_PIN = 2
B_PIN = 3

r = PWM(Pin(R_PIN), freq=1000, duty=0)
g = PWM(Pin(G_PIN), freq=1000, duty=0)
b = PWM(Pin(B_PIN), freq=1000, duty=0)


def set_color(red, green, blue):
    # red, green, blue：0-1023，0 是暗，1023 是最亮
    r.duty(red)
    g.duty(green)
    b.duty(blue)


def off():
    set_color(0, 0, 0)


print("LAB02 開始：RGB LED 輪流變色")

# 先用單色輪流亮，確認三隻腳都接對了
colors = [
    ("紅", 1023, 0, 0),
    ("綠", 0, 1023, 0),
    ("藍", 0, 0, 1023),
    ("黃", 1023, 1023, 0),
    ("紫", 1023, 0, 1023),
    ("青", 0, 1023, 1023),
    ("白", 1023, 1023, 1023),
]

while True:
    for name, red, green, blue in colors:
        print("顏色：", name)
        set_color(red, green, blue)
        time.sleep(1)

    # 小練習：慢慢淡入淡出紅色，體會 PWM 是怎麼調亮度的
    print("淡入淡出：紅色")
    for duty in range(0, 1024, 32):
        set_color(duty, 0, 0)
        time.sleep(0.05)
    for duty in range(1023, -1, -32):
        set_color(duty, 0, 0)
        time.sleep(0.05)
    off()
    time.sleep(0.5)
