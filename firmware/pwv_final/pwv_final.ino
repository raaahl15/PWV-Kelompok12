// =====================================================================
//  PWV 2-Titik - Firmware FINAL (ESP32)          Kelompok 2 - Topik 12
//  Instrumentasi Medis, DTNTF FT UGM 2026
// ---------------------------------------------------------------------
//  CH1 (jari tangan) -> GPIO34   |   CH2 (jari kaki) -> GPIO35  (ADC1)
//  Laju cuplik 500 Hz per kanal, 12 bit, atenuasi 11 dB (~0..3,1 V)
//  Format serial (921600 baud), satu baris per sampel:
//      n,ch1,ch2          n = nomor sampel (cek sampel hilang & fs)
//  Perintah dari PC (opsional): 'r' = reset nomor sampel, 'i' = info
// =====================================================================

const int      PIN_CH1    = 34;
const int      PIN_CH2    = 35;
const int      PIN_LED    = 2;        // LED biru onboard = indikator hidup
const uint32_t FS_HZ      = 500;
const uint32_t PERIODE_US = 1000000UL / FS_HZ;   // 2000 us
const uint32_t BAUD       = 921600;

uint32_t tBerikut;
uint32_t nSampel = 0;

void infoPerangkat() {
  Serial.println("# PWV-2TITIK v1.0 | fs=500 | kolom=n,ch1,ch2 | ADC 12bit 11dB");
}

// ---- Charge pump: PWM 20 kHz di GPIO25 -> 2 dioda + 2 elektrolit -> sekitar -2 V untuk pin 4 TL082
const int PIN_PUMP = 25;
void mulaiChargePump() {
#if defined(ESP_ARDUINO_VERSION_MAJOR) && ESP_ARDUINO_VERSION_MAJOR >= 3
  ledcAttach(PIN_PUMP, 20000, 8);
  ledcWrite(PIN_PUMP, 128);
#else
  ledcSetup(0, 20000, 8);
  ledcAttachPin(PIN_PUMP, 0);
  ledcWrite(0, 128);
#endif
}

void setup() {
  mulaiChargePump();          // nyalakan -2 V untuk TL082 (versi daya USB)
  Serial.begin(BAUD);
  pinMode(PIN_LED, OUTPUT);
  analogReadResolution(12);
  analogSetPinAttenuation(PIN_CH1, ADC_11db);
  analogSetPinAttenuation(PIN_CH2, ADC_11db);
  delay(200);
  infoPerangkat();
  tBerikut = micros();
}

void loop() {
  // --- perintah dari PC ---
  if (Serial.available()) {
    char c = Serial.read();
    if (c == 'r') nSampel = 0;
    if (c == 'i') infoPerangkat();
  }

  // --- pencuplikan terjadwal 500 Hz (tidak drift: tBerikut += periode) ---
  if ((int32_t)(micros() - tBerikut) >= 0) {
    tBerikut += PERIODE_US;
    // Kalau sempat tertinggal jauh (mis. USB macet), sinkron ulang
    if ((int32_t)(micros() - tBerikut) > (int32_t)(10 * PERIODE_US)) tBerikut = micros() + PERIODE_US;

    int ch1 = analogRead(PIN_CH1);
    int ch2 = analogRead(PIN_CH2);

    char buf[24];
    int len = snprintf(buf, sizeof(buf), "%lu,%d,%d\n", (unsigned long)nSampel, ch1, ch2);
    Serial.write((const uint8_t*)buf, len);
    nSampel++;

    digitalWrite(PIN_LED, (nSampel / 250) & 1);   // kedip 1 Hz
  }
}
