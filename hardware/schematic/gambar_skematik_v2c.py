"""Skematik v2c: 1 kanal TL082 diacu ke VREF + catu (charge pump -2 V, VREF 1,65 V). Jalankan dari root repo."""
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib'); schemdraw.config(fontsize=10)
with schemdraw.Drawing(file='hardware/schematic/PPG_1kanal_v2c.png', dpi=200, show=False) as d:
    op1 = elm.Opamp(leads=True).anchor('center').at((0, 0)).label('U1A', loc='center', fontsize=8); d += op1
    d += elm.Line().at(op1.in2).left(0.5); d += elm.Line().down(1.4); d += elm.Dot(open=True).label('VREF', loc='bottom')
    d += elm.Line().at(op1.in1).left(1.5).dot(); n_in = d.here
    d += elm.Photodiode().down(2.2).reverse().label('PD', loc='top', ofst=0.25); d += elm.Dot(open=True).label('VREF', loc='bottom')
    d += elm.Line().at(n_in).up(1.6); d += elm.Resistor().tox(op1.out[0]).label('Rf1 100 kΩ'); d += elm.Line().toy(op1.out)
    d += elm.Line().at(n_in).up(3.2); d += elm.Capacitor().tox(op1.out[0]).label('Cf1 100 nF'); d += elm.Line().toy(op1.out)
    d += elm.Dot().at(op1.out)
    d += elm.Line().at(op1.out).right(0.4)
    d += elm.Capacitor(polar=True).right(2.0).label('Cin 10 µF', loc='bottom', ofst=0.15).dot(); nb = d.here
    d += elm.Resistor().at(nb).down(2.2).label('Rb 100 kΩ', loc='bottom'); d += elm.Dot(open=True).label('VREF', loc='bottom')
    d += elm.Line().at(nb).right(3.2); p2 = d.here
    op2 = elm.Opamp(leads=True).flip().anchor('in2').at(p2).label('U1B', loc='center', fontsize=8); d += op2
    d += elm.Line().at(op2.in1).left(0.7).dot(); nm = d.here
    d += elm.Line().at(nm).left(0.9).dot(); nr = d.here
    d += elm.Resistor().at(nr).down(2.0).label('Rg 1 kΩ', loc='bottom'); d += elm.Dot(open=True).label('VREF', loc='bottom')
    d += elm.Line().at(nm).down(1.6); d += elm.Resistor().tox(op2.out[0]).label('Rf2 100 kΩ', loc='bottom'); d += elm.Line().toy(op2.out)
    d += elm.Line().at(nm).down(3.2); d += elm.Capacitor().tox(op2.out[0]).label('Cf2 100 nF', loc='bottom'); d += elm.Line().toy(op2.out)
    d += elm.Dot().at(op2.out)
    d += elm.Line().at(op2.out).right(0.4)
    d += elm.Capacitor(polar=True).right(2.0).reverse().label('Cc 10 µF', loc='bottom', ofst=0.15).dot(); b = d.here
    d += elm.Resistor().up(2).label('100 kΩ', loc='bottom'); d += elm.Vdd().label('3V3')
    d += elm.Resistor().at(b).down(2).label('100 kΩ', loc='bottom'); d += elm.Ground()
    d += elm.Resistor().at(b).right(2.2).label('1 kΩ').dot(); g = d.here
    d += elm.Diode().up(1.8).label('1N4148', loc='bottom'); d += elm.Vdd().label('3V3')
    d += elm.Diode().at(g).down(1.8).reverse().label('1N4148', loc='bottom'); d += elm.Ground()
    d += elm.Line().at(g).right(1.0); d += elm.Dot(open=True).label('ADC ESP32\nGPIO34 / 35', loc='right')
    d += elm.Label().at((-3.5, -5.8)).label('U1 = TL082: pin 8 = +5 V (VIN USB), pin 4 = NEG ≈ −2 V, decoupling 100 nF tiap pin. LED IR: +5 V → 220 Ω → LED → GND.', halign='left', fontsize=8)

with schemdraw.Drawing(file='hardware/schematic/catu_v2c.png', dpi=200, show=False) as d:
    # charge pump
    d += elm.Dot(open=True).label('GPIO25\nPWM 20 kHz', loc='left')
    d += elm.Capacitor(polar=True).right(2.4).label('C1 10 µF', loc='top').dot(); nN = d.here
    d += elm.Diode().at(nN).down(2.2).label('D1 1N4148', loc='bottom'); d += elm.Ground()
    d += elm.Line().at(nN).right(0.6)
    d += elm.Diode().right(2.2).reverse().label('D2 1N4148', loc='top').dot(); nNeg = d.here
    d += elm.Capacitor(polar=True).at(nNeg).down(2.2).reverse().label('C2 10 µF', loc='bottom'); d += elm.Ground()
    d += elm.Line().at(nNeg).right(1.2); d += elm.Dot(open=True).label('NEG ≈ −2 V\n(pin 4 TL082)', loc='right')
    # VREF
    d += elm.Vdd().at((11, 1.2)).label('3V3')
    d += elm.Resistor().down(2.0).label('1 kΩ', loc='bottom').dot(); v = d.here
    d += elm.Resistor().down(2.0).label('1 kΩ', loc='bottom'); d += elm.Ground()
    d += elm.Line().at(v).right(1.4).dot(); v2 = d.here
    d += elm.Capacitor(polar=True).down(2.0).label('10 µF', loc='bottom'); d += elm.Ground()
    d += elm.Line().at(v2).right(1.4).dot(); v3 = d.here
    d += elm.Capacitor().down(2.0).label('100 nF', loc='bottom'); d += elm.Ground()
    d += elm.Line().at(v3).right(1.0); d += elm.Dot(open=True).label('VREF 1,65 V', loc='right')
