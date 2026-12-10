
#include <WiFi.h>
#include <WebServer.h>

const char* ssid = "Mamatha";
const char* password = "12345678";

WebServer server(80);

void handleAlert() {
  if (server.hasArg("message")) {
    String alert = server.arg("message");

    Serial.println();
    Serial.println("===== SECURITY ALERT RECEIVED =====");
    Serial.print("Alert: ");
    Serial.println(alert);
    Serial.println("===================================");

    server.send(200, "text/plain", "Alert received successfully!");
  } else {
    server.send(400, "text/plain", "No alert message received");
  }
}

void setup() {
  Serial.begin(115200);
  delay(1000);

  Serial.println("ESP32-S3 SECURITY ALERT SYSTEM");

  WiFi.begin(ssid, password);

  Serial.print("Connecting to Wi-Fi");

  int attempts = 0;

while (WiFi.status() != WL_CONNECTED && attempts < 30) {
  delay(1000);
  Serial.print(".");
  attempts++;
}

if (WiFi.status() == WL_CONNECTED) {
  Serial.println();
  Serial.println("Wi-Fi Connected!");
  Serial.print("IP Address: ");
  Serial.println(WiFi.localIP());
} else {
  Serial.println();
  Serial.println("Wi-Fi connection failed!");
  Serial.println("Check Wi-Fi name and password.");
  return;
}
  Serial.println();
  Serial.println("Wi-Fi Connected!");

  Serial.print("IP Address: ");
  Serial.println(WiFi.localIP());

  server.on("/alert", HTTP_GET, handleAlert);

  server.begin();

  Serial.println("Security Alert Server Started!");
  Serial.println("Waiting for alerts...");
}

void loop() {
  server.handleClient();
}
