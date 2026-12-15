"""Skematik 1 kanal desain v1.1. Jalankan dari root repo."""
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib'); schemdraw.config(fontsize=10)
with schemdraw.Drawing(file='hardware/schematic/PPG_1kanal_v1_1.png', dpi=200, show=False) as d:
    # Tahap 1: TIA
    op1 = elm.Opamp(leads=True).anchor('center').at((0, 0)).label('U1A', loc='center', fontsize=8); d += op1
    d += elm.Line().at(op1.in2).left(0.4); d += elm.Ground()
    d += elm.Line().at(op1.in1).left(1.5).dot(); n_in = d.here
    d += elm.Photodiode().down(2.2).reverse().label('PD', loc='top', ofst=0.25); d += elm.Ground()
    d += elm.Line().at(n_in).up(1.6); d += elm.Resistor().tox(op1.out[0]).label('Rf1 100 kΩ'); d += elm.Line().toy(op1.out)
    d += elm.Line().at(n_in).up(3.2); d += elm.Capacitor().tox(op1.out[0]).label('Cf1 100 nF'); d += elm.Line().toy(op1.out)
    d += elm.Dot().at(op1.out)
    # Tahap 2: HPF pasif + non-inverting
    d += elm.Line().at(op1.out).right(0.4)
    d += elm.Capacitor(polar=True).right(2.0).label('Cin 10 µF', loc='bottom', ofst=0.15).dot(); nb = d.here
    d += elm.Resistor().at(nb).down(2.2).label('Rb 100 kΩ', loc='bottom'); d += elm.Ground()
    d += elm.Line().at(nb).right(3.2); p2 = d.here
    op2 = elm.Opamp(leads=True).flip().anchor('in2').at(p2).label('U1B', loc='center', fontsize=8); d += op2
    d += elm.Line().at(op2.in1).left(0.7).dot(); nm = d.here
    d += elm.Line().at(nm).left(0.9).dot(); nr = d.here
    d += elm.Resistor().at(nr).down(2.0).label('Rg 1 kΩ', loc='bottom'); d += elm.Ground()
    d += elm.Line().at(nm).down(1.6); d += elm.Resistor().tox(op2.out[0]).label('Rf2 100 kΩ', loc='bottom'); d += elm.Line().toy(op2.out)
    d += elm.Line().at(nm).down(3.2); d += elm.Capacitor().tox(op2.out[0]).label('Cf2 100 nF', loc='bottom'); d += elm.Line().toy(op2.out)
    d += elm.Dot().at(op2.out)
    # Tahap 3: level shift + proteksi
    d += elm.Line().at(op2.out).right(0.4)
    d += elm.Capacitor(polar=True).right(2.0).reverse().label('Cc 10 µF', loc='bottom', ofst=0.15).dot(); b = d.here
    d += elm.Resistor().up(2).label('100 kΩ', loc='bottom'); d += elm.Vdd().label('3V3')
    d += elm.Resistor().at(b).down(2).label('100 kΩ', loc='bottom'); d += elm.Ground()
    d += elm.Resistor().at(b).right(2.2).label('1 kΩ').dot(); g = d.here
    d += elm.Diode().up(1.8).label('1N4148', loc='bottom'); d += elm.Vdd().label('3V3')
    d += elm.Diode().at(g).down(1.8).reverse().label('1N4148', loc='bottom'); d += elm.Ground()
    d += elm.Line().at(g).right(1.0); d += elm.Dot(open=True).label('ADC ESP32\nGPIO34 / 35', loc='right')
    d += elm.Label().at((-3.5, -5.6)).label('U1 = TL082, catu ±9 V (pin 8 / pin 4, decoupling 100 nF). LED IR: +9 V → 390 Ω → LED → GND.', halign='left', fontsize=8)
