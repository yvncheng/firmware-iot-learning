# Cycle 1 純程式碼學習指南（不用實體設備）

目標：先在電腦上把程式邏輯學懂，之後接上 ESP32-S2 mini 時只剩接線與燒錄。

## 怎麼跑

在 `cycle-01` 資料夾執行模擬器（假的 `machine` 模組，Pin/PWM 只印狀態）：

```bash
python3 code-only-simulator.py lab01-blink.py
python3 code-only-simulator.py lab01b-nonblocking.py
python3 code-only-simulator.py lab02-rgb.py
```

模擬只能驗證邏輯與狀態變化，不能驗證接線、電壓、真實時序。

## 閱讀順序與要弄懂的事

1. `lab01-blink.py`：`Pin(15, Pin.OUT)` 是把 GPIO15 設成輸出；`led.value(1/0)` 是寫 HIGH/LOW；`while True` + `time.sleep` 是最陽春的韌體迴圈。Java 對照：`Thread.sleep()` 會卡住 thread，這裡也一樣。
2. `lab01b-nonblocking.py`：不用 sleep 阻塞，每圈用 `ticks_ms()` / `ticks_diff()` 檢查時間到了沒；`state` 變數是智慧開關狀態的雛形。這支目前只在 repo 之外的本地檔案，還沒推上 GitHub。
3. `lab02-rgb.py`：PWM 的 duty（0–1023）調亮度，三個 PWM 混色；注意腳位 GPIO 1/2/3 是範例，實體接線要對書上接線圖，共陽極模組 duty 要反過來。

## 自我檢查（能口頭回答就算過）

- GPIO 是什麼？輸出和輸入差在哪？
- 為什麼 `time.sleep(0.5)` 在韌體裡是問題？非阻塞寫法怎麼解？
- `ticks_diff` 為什麼不能用一般的減法代替？
- PWM 的 duty 512 大約是多亮？freq 又是在調什麼？
- LAB02 的 `set_color(1023, 1023, 0)` 為什麼是黃色？

## 小練習（改程式，用模擬器驗證）

1. LAB01：閃爍改成亮 0.1 秒、滅 0.9 秒（心跳感）。
2. LAB01b：`INTERVAL_MS` 改 200，觀察印字頻率；再加一個計數器，每切換 10 次印一行提示。
3. LAB02：新增一個顏色（例如粉紅 1023, 512, 512），並把淡入淡出改成綠色。

## 之後接實體時才需要確認的

- Thonny 連接埠、MicroPython 燒錄、USB 線是否可傳輸資料
- RGB 模組實際接線腳位與共陰/共陽
- GPIO15 內建 LED 實際亮滅方向
