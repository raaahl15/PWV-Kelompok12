// =====================================================================
//  PWV 2-Titik - VERSI ARDUINO SAJA (tanpa Python)   Kelompok 2 - Topik 12
//  Semua hitungan (filter, kaki gelombang, dt, PWV, HR) di ESP32.
// ---------------------------------------------------------------------
//  CH1 jari tangan -> GPIO34 | CH2 jari kaki -> GPIO35 | fs 500 Hz
//  Serial 115200. Ketik perintah di Serial Monitor (Enter):
//     L60   -> set dL = 60 cm (selisih jarak kaki - tangan)
//     k     -> kalibrasi K3 30 s (CH1 & CH2 di jari yang sama)
//     b0    -> reset bias ke 0
//     p     -> mode PLOTTER (gelombang, buka Tools > Serial Plotter)
//     m     -> mode MONITOR (hasil dt / PWV / HR per denyut)
//  dL dan bias tersimpan di flash (tidak hilang saat ESP32 mati).
// =====================================================================
#include <Preferences.h>
#include <math.h>

const int   PIN_CH1 = 34, PIN_CH2 = 35;
const float FS = 500.0f;
const uint32_t PERIODE_US = 2000;
const int   BUF = 512;            // ~1 s riwayat sinyal per kanal
const int   NDT = 15;             // jumlah dt untuk median

Preferences pref;
float dL_cm = 0, bias_ms = 0;
bool  modePlot = false;

// ------------------------------------------------ filter biquad (Butterworth)
struct Biquad {
  float b0, b1, b2, a1, a2, z1 = 0, z2 = 0;
  void lpf(float fc) { set(fc, true); }
  void hpf(float fc) { set(fc, false); }
  void set(float fc, bool low) {
    float K = tanf(M_PI * fc / FS), Q = 0.70710678f, n = 1 / (1 + K / Q + K * K);
    if (low) { b0 = K * K * n; b1 = 2 * b0; b2 = b0; }
    else     { b0 = n; b1 = -2 * b0; b2 = b0; }
    a1 = 2 * (K * K - 1) * n; a2 = (1 - K / Q + K * K) * n;
  }
  float f(float x) { float y = b0 * x + z1; z1 = b1 * x - a1 * y + z2; z2 = b2 * x - a2 * y; return y; }
};

// ------------------------------------------------ detektor kaki gelombang
struct Kanal {
  Biquad hp, lp;
  float y[BUF];               // sinyal terfilter (ring buffer)
  uint32_t n = 0;             // nomor sampel
  float smax = 1;             // kemiringan maks adaptif
  float amax = 1;             // amplitudo denyut adaptif
  uint32_t nPuncakAkhir = 0;
  bool naik = false;
  float dPuncak = 0;

  void init() { hp.hpf(0.5f); lp.lpf(10.0f); for (int i = 0; i < BUF; i++) y[i] = 0; }
  float at(uint32_t k) { return y[k % BUF]; }

  // proses 1 sampel; return waktu kaki (dalam sampel, pecahan) atau -1
  float proses(float x) {
    float v = lp.f(hp.f(x));
    y[n % BUF] = v;
    float foot = -1;
    if (n > 2) {
      float d = at(n) - at(n - 1);
      smax *= 0.9995f;                                  // lupa pelan-pelan
      if (d > smax) smax = d;
      if (d > 0.5f * smax) naik = true;                 // sedang fase naik curam (sistolik)
      // puncak: turunan berubah tanda setelah fase naik
      if (naik && d <= 0) {
        naik = false;                                   // selalu reset (cegah deteksi palsu)
        if (n - nPuncakAkhir < (uint32_t)(0.33f * FS) || n <= BUF) { n++; return -1; }
        uint32_t pk = n - 1;
        // titik kemiringan maks dalam 250 ms sebelum puncak
        uint32_t ms = pk; float dm = 0;
        for (uint32_t k = pk - (uint32_t)(0.25f * FS); k < pk; k++) {
          float dk = at(k) - at(k - 1);
          if (dk > dm) { dm = dk; ms = k; }
        }
        // lembah: minimum dalam 300 ms sebelum titik kemiringan maks
        uint32_t tr = ms; float ym = at(ms);
        for (uint32_t k = ms - (uint32_t)(0.30f * FS); k < ms; k++)
          if (at(k) < ym) { ym = at(k); tr = k; }
        // tolak denyut yang amplitudonya terlalu kecil (gelombang diastolik/noise)
        float amp = at(pk) - ym;
        amax = 0.9f * amax + 0.1f * amp;
        if (amp < 0.5f * amax) { n++; return -1; }
        nPuncakAkhir = n;
        // kemiringan pakai beda tengah (lebih akurat)
        float slope = (at(ms + 1) - at(ms - 1)) / 2.0f;
        if (slope > 0) foot = (float)ms - (at(ms) - ym) / slope;  // perpotongan tangen
      }
    }
    n++;
    return foot;
  }
} ch[2];

// ------------------------------------------------ dt, PWV, HR
float dtBuf[NDT]; int nDt = 0, iDt = 0;
float kaki1[4];   int iK1 = 0;   bool terpakai1[4];
float kakiAkhir1 = -1, rrBuf[8]; int nRR = 0, iRR = 0;
uint32_t nDenyut = 0;

// K3
bool kalib = false; uint32_t kalibMulai = 0; float kalibDt[64]; int nKalib = 0;

float median(float* a, int n) {
  float t[64]; for (int i = 0; i < n; i++) t[i] = a[i];
  for (int i = 1; i < n; i++) { float v = t[i]; int j = i - 1; while (j >= 0 && t[j] > v) { t[j + 1] = t[j]; j--; } t[j + 1] = v; }
  return (n % 2) ? t[n / 2] : 0.5f * (t[n / 2 - 1] + t[n / 2]);
}

// median setelah buang outlier (|x - med| > 3*MAD)
float medianBersih(float* a, int n, int* nOk, float* sd) {
  float med = median(a, n), dev[64];
  for (int i = 0; i < n; i++) dev[i] = fabsf(a[i] - med);
  float mad = 1.4826f * median(dev, n) + 0.1f;
  float ok[64]; int m = 0;
  for (int i = 0; i < n; i++) if (dev[i] < 3 * mad) ok[m++] = a[i];
  float mean = 0; for (int i = 0; i < m; i++) mean += ok[i]; mean /= m;
  float s = 0; for (int i = 0; i < m; i++) s += (ok[i] - mean) * (ok[i] - mean);
  *sd = m > 1 ? sqrtf(s / (m - 1)) : 0; *nOk = m;
  return median(ok, m);
}

void kakiCH1(float f) {
  kaki1[iK1] = f; terpakai1[iK1] = false; iK1 = (iK1 + 1) % 4;
  if (kakiAkhir1 > 0) {
    float rr = (f - kakiAkhir1) / FS;
    if (rr > 0.33f && rr < 2.0f) { rrBuf[iRR] = rr; iRR = (iRR + 1) % 8; if (nRR < 8) nRR++; }
  }
  kakiAkhir1 = f;
}

void kakiCH2(float f) {
  // pasangkan dengan kaki CH1 terbaru yang belum terpakai, jendela -50..400 ms
  int best = -1; float bestDt = 1e9;
  for (int i = 0; i < 4; i++) {
    if (terpakai1[i]) continue;
    float dt = (f - kaki1[i]) / FS * 1000.0f;
    if (dt > -50 && dt < 400 && fabsf(dt) < fabsf(bestDt)) { bestDt = dt; best = i; }
  }
  if (best < 0) return;
  terpakai1[best] = true;
  nDenyut++;

  if (kalib) { if (nKalib < 64) kalibDt[nKalib++] = bestDt; return; }

  dtBuf[iDt] = bestDt; iDt = (iDt + 1) % NDT; if (nDt < NDT) nDt++;
  if (modePlot || nDt < 5) return;

  int nOk; float sd;
  float dt = medianBersih(dtBuf, nDt, &nOk, &sd) - bias_ms;
  float hr = nRR >= 3 ? 60.0f / median(rrBuf, nRR) : 0;
  Serial.printf("Denyut %4lu | dt sekarang %6.1f ms | dt median %6.1f +- %4.1f ms (%d/%d) | ",
                (unsigned long)nDenyut, bestDt - bias_ms, dt, sd, nOk, nDt);
  if (dL_cm > 0 && dt > 5) Serial.printf("PWV %5.2f m/s | ", (dL_cm / 100.0f) / (dt / 1000.0f));
  else Serial.print("PWV  -- (isi L..) | ");
  Serial.printf("HR %3.0f bpm\n", hr);
}

void info() {
  Serial.println("\n=== PWV 2-Titik (Arduino saja) ===");
  Serial.printf("dL = %.1f cm | bias K3 = %.2f ms | mode = %s\n", dL_cm, bias_ms, modePlot ? "PLOTTER" : "MONITOR");
  Serial.println("Perintah: L60 (dL cm) | k (kalibrasi K3) | b0 (reset bias) | p (plotter) | m (monitor)\n");
}

void perintah() {
  static String s;
  while (Serial.available()) {
    char c = Serial.read();
    if (c != '\n' && c != '\r') { s += c; continue; }
    s.trim();
    if (s.length() == 0) continue;
    char k = tolower(s[0]);
    if (k == 'l') { float v = s.substring(1).toFloat(); if (v > 10 && v < 200) { dL_cm = v; pref.putFloat("dL", v); } }
    else if (k == 'b') { bias_ms = 0; pref.putFloat("bias", 0); }
    else if (k == 'p') modePlot = true;
    else if (k == 'm') modePlot = false;
    else if (k == 'k') { kalib = true; nKalib = 0; kalibMulai = millis(); modePlot = false;
                         Serial.println(">> Kalibrasi K3 30 s... CH1 & CH2 di jari yang SAMA, jangan bergerak"); }
    if (!modePlot) info();
    s = "";
  }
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
  Serial.begin(115200);
  analogReadResolution(12);
  analogSetPinAttenuation(PIN_CH1, ADC_11db);
  analogSetPinAttenuation(PIN_CH2, ADC_11db);
  pref.begin("pwv", false);
  dL_cm = pref.getFloat("dL", 0); bias_ms = pref.getFloat("bias", 0);
  ch[0].init(); ch[1].init();
  delay(300); info();
  Serial.println("Tunggu ~5 detik sampai sinyal stabil...");
}

uint32_t tBerikut = 0;
void loop() {
  perintah();
  if ((int32_t)(micros() - tBerikut) < 0) return;
  tBerikut = (tBerikut == 0 ? micros() : tBerikut) + PERIODE_US;

  int a = analogRead(PIN_CH1), b = analogRead(PIN_CH2);
  float f1 = ch[0].proses(a), f2 = ch[1].proses(b);
  if (f1 >= 0) kakiCH1(f1);
  if (f2 >= 0) kakiCH2(f2);

  if (modePlot && (ch[0].n % 5 == 0))                  // 100 Hz ke plotter
    Serial.printf("CH1:%.1f,CH2:%.1f\n", ch[0].at(ch[0].n - 1), ch[1].at(ch[1].n - 1) - 0);

  if (kalib && millis() - kalibMulai > 30000) {
    kalib = false;
    if (nKalib >= 5) {
      int nOk; float sd;
      bias_ms = medianBersih(kalibDt, nKalib, &nOk, &sd);
      pref.putFloat("bias", bias_ms);
      Serial.printf(">> K3 SELESAI: bias = %.2f +- %.2f ms (n = %d). Tersimpan.\n", bias_ms, sd, nOk);
    } else Serial.println(">> K3 GAGAL: denyut kurang terdeteksi, cek sensor lalu ulang 'k'");
    nDt = 0; iDt = 0;
  }
}
