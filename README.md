# firmware-iot-learning

Cheng 的 IoT 韌體學習筆記：從 Java 軟體工程師背景出發，學習怎麼寫韌體，方向偏向 IoT。

目標是先把韌體技能應用在生活上，之後也有可能轉成韌體工程師。目前還不確定具體作品，先從基礎開始探索。

## 入門路線

1. **補 C 語言與嵌入式思維**：指標、記憶體管理、位元運算、struct。Java 的邏輯與 OOP 基礎可沿用，重點是適應沒有 GC、直接碰硬體的寫法。練習：用 C 重寫一個熟悉的小邏輯。
2. **開發板與工具鏈**：建議 ESP32，內建 WiFi／BLE、便宜、社群大。先用 Arduino 快速上手，再轉 ESP-IDF 學正規韌體結構。工具：VS Code + PlatformIO。
3. **硬體互動基礎**：GPIO、PWM、ADC、I2C／SPI／UART、讀感測器。練習：按鈕控制 LED、讀溫濕度感測器。
4. **IoT 連網**：WiFi 連線、MQTT、BLE。練習：把感測器數據傳到手機或儀表板。
5. **第一個生活小專案**：智慧開關（已選定）。
6. **往韌體工程師延伸**：FreeRTOS 多工、省電、除錯、版本控管，並把作品整理成可展示的說明。

## 第一個專案：智慧開關

用 ESP32 的 GPIO 控制繼電器，再用 WiFi 從手機開關。

分三步走：
1. 先用 LED 模擬開關邏輯
2. 再用繼電器控制低壓負載
3. 最後才接市電燈具

安全提醒：接市電前務必用有光耦隔離的繼電器模組、做好絕緣，不熟悉市電接線請找專業人員協助，不可帶電操作。

## 程式架構

- `main.cpp`：`setup()` 初始化、`loop()` 跑狀態機，不要用長 `delay()` 卡住
- `config.h`：腳位定義、WiFi 設定，密碼不要進版控
- `switch_controller`：管開關狀態、`setOn`／`setOff`／`toggle`、按鈕防抖 50ms、開機預設 OFF
- `wifi_manager`：連 WiFi、斷線重連
- `remote_control`：先做簡易 Web 控制，`/on`、`/off`、`/toggle`、`/status`，之後再換 MQTT（訂閱 `home/switch/set`、發布 `home/switch/state`）

流程：開機 → 繼電器預設 OFF → 連 WiFi → 啟動控制服務 → 迴圈同時處理實體按鈕與遠端指令，保持狀態同步。

Java 對照：Java 的 class 大概對應 C++ 的 class／struct＋函式，最大的差別是沒有 GC，記憶體要自己顧。

## 檔案

- `smart-switch-led.ino`：LED 模擬版範例程式，GPIO 2 內建 LED、GPIO 4 按鈕、Web 控制。跑通之後把 `LED_PIN` 換成繼電器腳位就能接繼電器。
