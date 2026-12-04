// PPG 2 kanal - uji awal (WO-005) - Kelompok 2 IM
// CH1 (jari tangan) = GPIO34, CH2 (jari kaki) = GPIO35
// Sampling 500 Hz per kanal. Buka Tools > Serial Plotter, baud 115200.

const int PIN_CH1 = 34;
const int PIN_CH2 = 35;
const uint32_t PERIODE_US = 2000;   // 2000 us = 500 Hz

uint32_t tBerikut;

void setup() {
  Serial.begin(115200);
  analogReadResolution(12);         // 0..4095
  analogSetAttenuation(ADC_11db);   // rentang sekitar 0..3,1 V
  tBerikut = micros();
}

void loop() {
  if ((int32_t)(micros() - tBerikut) >= 0) {
    tBerikut += PERIODE_US;
    int ch1 = analogRead(PIN_CH1);
    int ch2 = analogRead(PIN_CH2);
    Serial.print("CH1:"); Serial.print(ch1);
    Serial.print(",CH2:"); Serial.println(ch2);
  }
}
