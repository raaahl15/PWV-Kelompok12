import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib'); schemdraw.config(fontsize=11)
with schemdraw.Drawing(file='/home/user/PWV-Kelompok12/hardware/schematic/PPG_1kanal_v1.png', dpi=160, show=False) as d:
    # ---- TIA ----
    op1 = elm.Opamp(leads=True).anchor('center').at((0,0)).label('U1A\nTL082', loc='center', fontsize=9)
    d += op1
    d += elm.Line().at(op1.in2).left(0.5)
    d += elm.Ground()
    d += elm.Line().at(op1.in1).left(1.5).dot(); n_in=d.here
    d += (pd := elm.Photodiode().down(2.2).reverse().label('PD\n(katoda\nke atas)', loc='top', ofst=0.3))
    d += elm.Ground()
    d += elm.Line().at(n_in).up(1.6)
    d += (rf := elm.Resistor().right(4.25).label('Rf1 470 kΩ'))
    d += elm.Line().down(1.6+0.0).toy(op1.out); 
    d += elm.Line().at(n_in).up(3.2)
    d += elm.Capacitor().right(4.25).label('Cf1 22 nF')
    d += elm.Line().down(1.6)
    d += elm.Dot().at(op1.out)
    d += elm.Label().at((-4.2,5.3)).label('TAHAP 1: Transimpedance (arus → tegangan)\nfc = 1/(2π·470k·22n) ≈ 15 Hz', halign='left')
    # ---- Stage 2 ----
    d += elm.Line().at(op1.out).right(0.6).dot(); a=d.here
    d += elm.Capacitor(polar=True).right(2).label('Cin 100 µF\n(+ ke kiri)', loc='bottom')
    d += elm.Resistor().right(2).label('Rin 10 kΩ', loc='bottom').dot(); n2=d.here
    op2 = elm.Opamp(leads=True).anchor('in1').at((n2[0]+0.8,n2[1])).label('U1B\nTL082', loc='center', fontsize=9)
    d += elm.Line().at(n2).to(op2.in1)
    d += op2
    d += elm.Line().at(op2.in2).left(0.5)
    d += elm.Ground()
    d += elm.Line().at(n2).up(1.6)
    d += elm.Resistor().tox(op2.out[0]).label('Rf2 1 MΩ')
    d += elm.Line().toy(op2.out)
    d += elm.Line().at(n2).up(3.2)
    d += elm.Capacitor().tox(op2.out[0]).label('Cf2 15 nF')
    d += elm.Line().down(1.6)
    d += elm.Label().at((a[0]+1.0,5.6)).label('TAHAP 2: Band-pass aktif (inverting)\nHPF 1/(2π·10k·100µ) ≈ 0,16 Hz\nGain −1M/10k = −100 · LPF 1/(2π·1M·15n) ≈ 10,6 Hz', halign='left')
    # ---- Level shift to ESP32 ----
    d += elm.Line().at(op2.out).right(0.6).dot()
    d += elm.Capacitor(polar=True).right(2).reverse().label('Cc 47 µF\n(+ ke kanan)', loc='bottom').dot(); b=d.here
    d += elm.Resistor().up(2).label('100 kΩ', loc='bottom')
    d += elm.Vdd().label('3V3 ESP32')
    d += elm.Resistor().at(b).down(2).label('100 kΩ', loc='bottom')
    d += elm.Ground()
    d += elm.Resistor().at(b).right(2.2).label('1 kΩ').dot(); g=d.here
    d += elm.Diode().up(1.8).label('1N4148', loc='bottom')
    d += elm.Vdd().label('3V3')
    d += elm.Diode().at(g).down(1.8).reverse().label('1N4148', loc='bottom')
    d += elm.Ground()
    d += elm.Line().at(g).right(1.2)
    d += elm.Dot(open=True).label('GPIO34 (CH1)\nGPIO35 (CH2)', loc='right')
    d += elm.Label().at((b[0]-0.3,-4.6)).label('TAHAP 3: geser level ke 0–3,3 V\nbias 1,65 V · proteksi ADC', halign='left')
    # ---- LED driver ----
    d += elm.Vdd().at((-4,-4.2)).label('+9 V')
    d += elm.Resistor().down(2).label('R_LED 390 Ω')
    d += elm.LED().down(2).label('LED IR')
    d += elm.Ground()
    d += elm.Label().at((-2.6,-5.2)).label('Penggerak LED (±18 mA)\nTL082: pin 8 → +9 V, pin 4 → −9 V\n100 nF di pin 8–GND dan pin 4–GND', halign='left')
