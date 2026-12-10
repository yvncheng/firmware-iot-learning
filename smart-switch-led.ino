// 智慧開關 — LED 模擬版（ESP32 + Arduino）
// 用途：先用 LED 練習開關邏輯，跑通按鈕＋網頁控制後，
// 再把 LED_PIN 換成繼電器腳位（例如 GPIO 5）就能控制繼電器。
// 安全提醒：接市電前務必用有光耦隔離的繼電器模組、做好絕緣，
// 不熟悉市電接線請找專業人員協助，不可帶電操作。
//
// 使用方式：
// 1. Arduino IDE 安裝 ESP32 開發板，選好開發板與 COM 埠
// 2. 把下方 ssid / password 換成你家 WiFi
// 3. 上傳後打開 Serial Monitor（115200），看印出的 IP
// 4. 瀏覽器打開 http://<IP>/ ，點開／關測試

#include <WiFi.h>
#include <WebServer.h>

// ---- 請修改這裡 ----
const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";

// ---- 腳位定義 ----
// LED_PIN 現在是內建 LED（多數 ESP32 開發板是 GPIO 2）
// 之後接繼電器時，改成繼電器模組的 IN 腳，例如 5
const int LED_PIN = 2;
// 實體按鈕接 GPIO 4 到 GND，用 INPUT_PULLUP，平常是 HIGH，按下是 LOW
const int BUTTON_PIN = 4;

bool switchOn = false;  // 開關狀態：Java 的 boolean 欄位概念
WebServer server(80);

// 防抖用的狀態
int lastButtonState = HIGH;
int buttonState = HIGH;
unsigned long lastDebounceTime = 0;
const unsigned long debounceDelay = 50;  // 50ms

// 統一改狀態的地方：按鈕和網頁都走這裡，狀態才不會不同步
// Java 對照：像一個 setter，改狀態＋改硬體輸出一起做
void setSwitch(bool on) {
  switchOn = on;
  digitalWrite(LED_PIN, on ? HIGH : LOW);
  Serial.print("Switch: ");
  Serial.println(on ? "ON" : "OFF");
}

void handleRoot() {
  String html = "<h1>智慧開關 LED 版</h1>";
  html += "<p>狀態：";
  html += switchOn ? "ON" : "OFF";
  html += "</p>";
  html += "<p><a href=\"/on\">開</a> | <a href=\"/off\">關</a> | <a href=\"/toggle\">切換</a></p>";
  html += "<p><a href=\"/status\">看狀態 (JSON)</a></p>";
  server.send(200, "text/html", html);
}

void handleOn() {
  setSwitch(true);
  server.send(200, "text/plain", "ON");
}

void handleOff() {
  setSwitch(false);
  server.send(200, "text/plain", "OFF");
}

void handleToggle() {
  setSwitch(!switchOn);
  server.send(200, "text/plain", switchOn ? "ON" : "OFF");
}

void handleStatus() {
  String json = String("{\"on\":") + (switchOn ? "true" : "false") + "}";
  server.send(200, "application/json", json);
}

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);  // 開機預設 OFF，安全起見
  pinMode(BUTTON_PIN, INPUT_PULLUP);

  Serial.print("Connecting to WiFi");
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println();
  Serial.print("IP: ");
  Serial.println(WiFi.localIP());

  server.on("/", handleRoot);
  server.on("/on", handleOn);
  server.on("/off", handleOff);
  server.on("/toggle", handleToggle);
  server.on("/status", handleStatus);
  server.begin();
  Serial.println("Web server started");
}

void loop() {
  // 處理網頁請求，Java 對照：像 event loop，不能用長 delay 卡住
  server.handleClient();

  // 讀按鈕＋防抖：狀態改變後等 50ms 穩定才算一次按下
  int reading = digitalRead(BUTTON_PIN);
  if (reading != lastButtonState) {
    lastDebounceTime = millis();
  }
  if ((millis() - lastDebounceTime) > debounceDelay) {
    if (reading != buttonState) {
      buttonState = reading;
      if (buttonState == LOW) {  // 按下
        setSwitch(!switchOn);
      }
    }
  }
  lastButtonState = reading;
}
