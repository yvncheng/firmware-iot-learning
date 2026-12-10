# 循環 1：先讓板子動起來（教具第 1 章）

目標：把 ESP32-S2 mini 連上電腦，用 Python 讓 LED 閃起來，弄懂數位輸出和迴圈怎麼對應到硬體。

## 學什麼

- Python 開發環境、S2 mini 連接設定
- 數位輸出：GPIO 設成輸出，HIGH / LOW 控制 LED
- 迴圈：`while True` 一直重複，就是韌體的 `loop()` 概念
- Java 對照：Java 要寫 class、型別、main 方法，Python 在 MicroPython 上只要幾行就能直接操作腳位。重點不是語法少，而是熟悉直接碰硬體的感覺。

## 硬體

- 板子：ESP32-S2 mini（LOLIN S2 Mini），單核 240 MHz、WiFi、4MB Flash、原生 USB-C
- 內建藍色 LED 在 GPIO15，HIGH = 亮
- RGB LED 模組：R、G、B 三隻腳分別接 GPIO，用 PWM 調顏色，GND 接 GND、VCC 接 3V3
- 注意：S2 mini 沒有藍牙，所有腳位都是 3.3V，不要接 5V 訊號

## 環境設定

1. 從 micropython.org 下載 LOLIN_S2_MINI 的韌體，燒錄到板子
2. 用 Thonny，解譯器選 MicroPython (ESP32)，選對 USB 埠
3. S2 mini 是原生 USB，沒有另外的 USB 轉序列晶片，Arduino 模式要開 USB CDC On Boot
4. 若電腦抓不到埠，按住板子上的 0 號按鈕（GPIO0），再按一下 RST，重進下載模式

## 實作

### LAB01 閃爍內建 LED

檔案：`lab01-blink.py`

- 內建 LED 在 GPIO15，不用接線
- 每 0.5 秒亮滅一次，Shell 會印出 LED ON / OFF
- 改一小點：把 0.5 改成 0.2 或 1，看看閃爍速度怎麼變

### LAB02 閃爍彩色 LED

檔案：`lab02-rgb.py`

- RGB 模組的 R、G、B 接三個 GPIO，範例用 GPIO 1、2、3，請對照書上接線圖調整
- 用 PWM 的 duty（0-1023）調亮度，混出紅、綠、藍、黃、紫、青、白
- 小練習在程式最後：紅色淡入淡出，體會 PWM 怎麼調亮度
- 若模組是共陽極，把 duty 的 0 和 1023 對調即可

## 驗收

- [ ] LAB01：內建 LED 會亮滅，Shell 有印出 ON / OFF
- [ ] LAB02：RGB 會輪流變七種顏色，淡入淡出有漸亮漸暗
- [ ] 能說出 GPIO15 是什麼、PWM 的 duty 是在調什麼
- [ ] 把改過的閃爍速度或顏色順序存成自己的版本

## 卡住時先檢查

- LED 完全不亮：先確認是不是 GPIO15，S2 mini 的內建 LED 不在 GPIO2
- Thonny 連不上：換一條 Type-C 傳輸線，確認是傳輸線不是只有充電線；再試一次 BOOT + RST
- RGB 顏色不對：先一次只亮一個顏色，確認 R、G、B 三隻腳有沒有接錯
- 程式跑一半停住：檢查是不是縮排錯了，Python 靠縮排分區塊

## 完成後

把程式推到 GitHub，寫下做了什麼、哪裡卡住、改了什麼，跑通才進循環 2。
