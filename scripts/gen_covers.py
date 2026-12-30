# -*- coding: utf-8 -*-
"""
Generate 50 bespoke project covers as SVG.

Why SVG rather than photography or AI art: every cover here is a *diagram of
the thing itself*. The kiln controller shows thermal zones; the vibration node
shows an FFT; the mesh network shows actual mesh topology. A stock render of
"generic technology" says nothing — a schematic says what the project is
before a single word is read.

Each is ~2-4 KB, resolution-independent, and drawn from a shared brand system:
domain-tinted accents, a hairline grid, and a soft glow that matches the site.

Run:  python3 scripts/gen_covers.py
"""
import json
import math
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'media', 'covers')
os.makedirs(OUT, exist_ok=True)

W, H = 1200, 675

# domain palettes — hardware runs warm, intelligence runs violet
PAL = {
    'hw':  ('#4c8dff', '#f5a524', '#22d3ee'),
    'sw':  ('#4c8dff', '#8b5cf6', '#22d3ee'),
    'ai':  ('#8b5cf6', '#d946ef', '#4c8dff'),
    'ops': ('#22d3ee', '#4c8dff', '#34d399'),
    'web': ('#f472b6', '#8b5cf6', '#4c8dff'),
}


def head(dom, seed):
    a, b, c = PAL[dom]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#080a12"/><stop offset="1" stop-color="#05060b"/></linearGradient>
<linearGradient id="ac" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>
<linearGradient id="ac2" x1="0" y1="1" x2="1" y2="0">
<stop offset="0" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>
<radialGradient id="glow" cx="50%" cy="50%" r="50%">
<stop offset="0" stop-color="{a}" stop-opacity=".30"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>
<filter id="sf" x="-40%" y="-40%" width="180%" height="180%">
<feGaussianBlur stdDeviation="9"/></filter>
<pattern id="gr" width="48" height="48" patternUnits="userSpaceOnUse">
<path d="M48 0H0v48" fill="none" stroke="#ffffff" stroke-opacity=".05" stroke-width="1"/></pattern>
</defs>
<linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="{a}" stop-opacity="0"/>
<stop offset="0.5" stop-color="{a}" stop-opacity=".55"/>
<stop offset="1" stop-color="{a}" stop-opacity="0"/>
<animateTransform attributeName="gradientTransform" type="translate"
  values="-1 0; 1 0; -1 0" dur="7s" repeatCount="indefinite"/>
</linearGradient>
<style>
/* Motion is opt-in per cover and always respects the reader's preference. */
@keyframes pulse {{ 0%,100% {{ opacity:.35 }} 50% {{ opacity:1 }} }}
@keyframes drift {{ 0%,100% {{ transform:translateY(0) }} 50% {{ transform:translateY(-6px) }} }}
@keyframes dash  {{ to {{ stroke-dashoffset:0 }} }}
@keyframes blink {{ 0%,45% {{ opacity:1 }} 50%,95% {{ opacity:.25 }} 100% {{ opacity:1 }} }}
.pulse {{ animation: pulse 2.6s ease-in-out infinite }}
.drift {{ animation: drift 5s ease-in-out infinite }}
.blink {{ animation: blink 3.2s steps(1) infinite }}
.draw  {{ stroke-dasharray: 2200; stroke-dashoffset: 2200; animation: dash 3.2s ease-out forwards }}
.d1 {{ animation-delay:.15s }} .d2 {{ animation-delay:.3s }} .d3 {{ animation-delay:.45s }}
.d4 {{ animation-delay:.6s }} .d5 {{ animation-delay:.75s }} .d6 {{ animation-delay:.9s }}
@media (prefers-reduced-motion: reduce) {{
  .pulse,.drift,.blink,.draw {{ animation: none }}
  .draw {{ stroke-dashoffset: 0 }}
}}
</style>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect width="{W}" height="{H}" fill="url(#gr)"/>
<ellipse cx="{600 + (seed % 5 - 2) * 90}" cy="{330 + (seed % 3 - 1) * 60}" rx="520" ry="330" fill="url(#glow)"/>
<rect width="{W}" height="{H}" fill="url(#sweep)" opacity=".22"/>'''


FOOT = '</svg>'



def xe(t):
    """Escape text destined for SVG text nodes. A literal '<' (e.g. "<2%")
    makes the whole document invalid XML and the image silently fails.
    Named xe, not x: several motif builders use `x` as a coordinate."""
    return (str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))

def rnd(seed):
    r = random.Random(seed)
    return r


# ───────────────────────────────────────────────────────── motif builders
def m_kiln(r):
    """Eight stacked heat zones, each holding its setpoint."""
    o = []
    for i in range(8):
        y = 120 + i * 56
        t = i / 7
        col = f'rgb({int(76 + t * 179)},{int(141 - t * 24)},{int(255 - t * 219)})'
        wdt = 340 + math.sin(i * 1.3) * 90
        o.append(f'<rect class="pulse d{(i % 6) + 1}" x="200" y="{y}" width="{wdt:.0f}" height="30" rx="4" fill="{col}" fill-opacity=".22"/>')
        o.append(f'<rect x="200" y="{y}" width="{wdt:.0f}" height="30" rx="4" fill="none" stroke="{col}" stroke-opacity=".55"/>')
        o.append(f'<line x1="{200 + wdt:.0f}" y1="{y - 6}" x2="{200 + wdt:.0f}" y2="{y + 36}" stroke="{col}" stroke-width="2"/>')
        o.append(f'<text x="150" y="{y + 21}" fill="#7d879e" font-family="monospace" font-size="15">Z{i + 1}</text>')
    o.append('<line class="blink" x1="700" y1="100" x2="700" y2="600" stroke="#f5a524" stroke-width="1.5" stroke-dasharray="6 6" stroke-opacity=".7"/>')
    o.append('<text x="716" y="118" fill="#f5a524" font-family="monospace" font-size="15">SETPOINT ±0.4°C</text>')
    return o


def m_vibe(r):
    """Time-domain trace above, FFT bars below — the whole point of the node."""
    o, pts = [], []
    for x in range(0, 720, 4):
        v = (math.sin(x / 14) * 34 + math.sin(x / 5.3) * 15 + math.sin(x / 2.1) * 6)
        pts.append(f'{200 + x},{210 + v:.1f}')
    o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="url(#ac)" stroke-width="2.2" filter="url(#sf)" opacity=".55"/>')
    o.append(f'<polyline class="draw" points="{" ".join(pts)}" fill="none" stroke="url(#ac)" stroke-width="2.2"/>')
    for i in range(46):
        h = abs(math.sin(i * 0.7) * math.cos(i * 0.28)) * 150 + 6
        if i in (7, 23):
            h = 190
        x = 200 + i * 15.6
        col = '#f5a524' if i in (7, 23) else '#4c8dff'
        cls = ' class="pulse"' if i in (7, 23) else ''
        o.append(f'<rect{cls} x="{x:.0f}" y="{560 - h:.0f}" width="9" height="{h:.0f}" rx="2" fill="{col}" fill-opacity="{.85 if i in (7,23) else .38}"/>')
    o.append('<text x="200" y="130" fill="#7d879e" font-family="monospace" font-size="14">TIME DOMAIN</text>')
    o.append('<text x="200" y="600" fill="#7d879e" font-family="monospace" font-size="14">FFT — 12 µA SLEEP</text>')
    return o


def m_bottling(r):
    """Conveyor with bottles and station markers."""
    o = ['<rect x="120" y="380" width="960" height="16" rx="8" fill="#171b26"/>',
         '<rect x="120" y="380" width="960" height="16" rx="8" fill="none" stroke="#4c8dff" stroke-opacity=".35"/>']
    for i in range(9):
        x = 170 + i * 112
        o.append(f'<rect class="drift d{(i % 6) + 1}" x="{x}" y="300" width="42" height="78" rx="9" fill="#4c8dff" fill-opacity=".16" stroke="#4c8dff" stroke-opacity=".6"/>')
        o.append(f'<rect x="{x + 14}" y="286" width="14" height="18" rx="3" fill="#4c8dff" fill-opacity=".45"/>')
        o.append(f'<rect x="{x + 4}" y="{356 - i * 2}" width="34" height="{18 + i * 2}" rx="4" fill="#22d3ee" fill-opacity=".5"/>')
    for i, lbl in enumerate(['FILL', 'CAP', 'LABEL', 'QC']):
        x = 230 + i * 240
        o.append(f'<line x1="{x}" y1="180" x2="{x}" y2="290" stroke="#f5a524" stroke-opacity=".5" stroke-dasharray="4 5"/>')
        o.append(f'<rect x="{x - 44}" y="150" width="88" height="30" rx="6" fill="#0a0c13" stroke="#f5a524" stroke-opacity=".5"/>')
        o.append(f'<text x="{x}" y="170" fill="#f5a524" font-family="monospace" font-size="13" text-anchor="middle">{lbl}</text>')
    o.append('<text x="120" y="470" fill="#7d879e" font-family="monospace" font-size="14">S7-1500 · PROFINET · +22% THROUGHPUT</text>')
    return o


def m_safeguard(r):
    """Two redundant stop channels — the whole SIL argument in one picture."""
    o = []
    for ch, y in ((1, 250), (2, 400)):
        o.append(f'<text x="120" y="{y - 30}" fill="#7d879e" font-family="monospace" font-size="14">CHANNEL {ch}</text>')
        o.append(f'<line x1="130" y1="{y}" x2="1070" y2="{y}" stroke="#1e2330" stroke-width="6"/>')
        o.append(f'<line x1="130" y1="{y}" x2="1070" y2="{y}" stroke="url(#ac)" stroke-width="2" stroke-opacity=".8"/>')
        for i in range(4):
            x = 250 + i * 220
            o.append(f'<rect x="{x - 30}" y="{y - 26}" width="60" height="52" rx="8" fill="#0a0c13" stroke="#4c8dff" stroke-opacity=".6"/>')
            o.append(f'<circle class="pulse d{(i % 4) + 1}" cx="{x}" cy="{y}" r="9" fill="#34d399" fill-opacity=".85"/>')
    o.append('<circle class="pulse" cx="1070" cy="325" r="52" fill="#f5a524" fill-opacity=".12" stroke="#f5a524" stroke-width="2"/>')
    o.append('<circle cx="1070" cy="325" r="30" fill="#f5a524" fill-opacity=".8"/>')
    o.append('<text x="1070" y="425" fill="#f5a524" font-family="monospace" font-size="13" text-anchor="middle">E-STOP</text>')
    o.append('<text x="120" y="540" fill="#7d879e" font-family="monospace" font-size="14">SIL 2 · &lt;18ms · SINGLE FAULT TOLERANT</text>')
    return o


def m_gateway(r):
    """Legacy protocols on the left, encrypted MQTT on the right."""
    o = []
    for i, p in enumerate(['MODBUS', 'CAN', 'RS-485', 'PROFI']):
        y = 190 + i * 90
        o.append(f'<rect x="110" y="{y}" width="150" height="56" rx="9" fill="#0a0c13" stroke="#f5a524" stroke-opacity=".45"/>')
        o.append(f'<text x="185" y="{y + 34}" fill="#f5a524" font-family="monospace" font-size="14" text-anchor="middle">{p}</text>')
        o.append(f'<path class="draw d{i + 1}" d="M260 {y + 28} C 360 {y + 28}, 400 337, 500 337" fill="none" stroke="#4c8dff" stroke-opacity=".4" stroke-width="1.6"/>')
    o.append('<rect x="500" y="255" width="200" height="165" rx="14" fill="#10131c" stroke="url(#ac)" stroke-width="2"/>')
    o.append('<text x="600" y="325" fill="#eef1f8" font-family="monospace" font-size="15" text-anchor="middle">GATEWAY</text>')
    o.append('<text x="600" y="352" fill="#7d879e" font-family="monospace" font-size="12" text-anchor="middle">filter · encrypt</text>')
    o.append('<rect class="pulse" x="560" y="370" width="80" height="26" rx="5" fill="#34d399" fill-opacity=".18" stroke="#34d399" stroke-opacity=".6"/>')
    o.append('<text x="600" y="388" fill="#34d399" font-family="monospace" font-size="11" text-anchor="middle">TLS</text>')
    for i in range(3):
        y = 250 + i * 80
        o.append(f'<path d="M700 337 C 800 337, 840 {y + 25}, 940 {y + 25}" fill="none" stroke="#22d3ee" stroke-opacity=".5" stroke-width="1.6"/>')
        o.append(f'<rect x="940" y="{y}" width="150" height="50" rx="9" fill="#0a0c13" stroke="#22d3ee" stroke-opacity=".5"/>')
        o.append(f'<text x="1015" y="{y + 31}" fill="#22d3ee" font-family="monospace" font-size="13" text-anchor="middle">MQTT/{i + 1}</text>')
    return o


def m_smartmeter(r):
    """Three phases, 120° apart."""
    o = []
    cols = ['#4c8dff', '#f5a524', '#22d3ee']
    for ph in range(3):
        pts = []
        for x in range(0, 900, 4):
            v = math.sin(x / 72 + ph * 2.094) * 105
            pts.append(f'{150 + x},{340 + v:.1f}')
        o.append(f'<polyline class="draw d{ph + 1}" points="{" ".join(pts)}" fill="none" stroke="{cols[ph]}" stroke-width="2.4" stroke-opacity=".85"/>')
        o.append(f'<text x="1070" y="{200 + ph * 30}" fill="{cols[ph]}" font-family="monospace" font-size="14">L{ph + 1}</text>')
    o.append('<line x1="150" y1="340" x2="1050" y2="340" stroke="#ffffff" stroke-opacity=".12"/>')
    o.append('<rect x="150" y="520" width="220" height="60" rx="10" fill="#0a0c13" stroke="#34d399" stroke-opacity=".5"/>')
    o.append('<text x="260" y="547" fill="#34d399" font-family="monospace" font-size="14" text-anchor="middle">ATECC608</text>')
    o.append('<text x="260" y="567" fill="#7d879e" font-family="monospace" font-size="11" text-anchor="middle">tamper-evident</text>')
    o.append('<text x="410" y="556" fill="#7d879e" font-family="monospace" font-size="14">CLASS ±0.5%</text>')
    return o


def m_agrimesh(r):
    """Mesh nodes over field rows, with hop links."""
    o = []
    for i in range(7):
        y = 170 + i * 62
        o.append(f'<path d="M110 {y} Q 600 {y - 16} 1090 {y}" fill="none" stroke="#34d399" stroke-opacity=".10" stroke-width="10"/>')
    nodes = [(r.randint(160, 1040), r.randint(180, 560)) for _ in range(14)]
    gw = (600, 360)
    for i, (x, y) in enumerate(nodes):
        d = math.hypot(x - gw[0], y - gw[1])
        if d < 340:
            o.append(f'<line x1="{x}" y1="{y}" x2="{gw[0]}" y2="{gw[1]}" stroke="#22d3ee" stroke-opacity=".3" stroke-width="1.3"/>')
        else:
            nx, ny = min(nodes, key=lambda n: math.hypot(n[0] - x, n[1] - y) + (999 if n == (x, y) else 0))
            o.append(f'<line x1="{x}" y1="{y}" x2="{nx}" y2="{ny}" stroke="#22d3ee" stroke-opacity=".22" stroke-width="1.2"/>')
    for x, y in nodes:
        o.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#22d3ee" fill-opacity=".75"/>')
        o.append(f'<circle class="pulse d{(x % 6) + 1}" cx="{x}" cy="{y}" r="15" fill="none" stroke="#22d3ee" stroke-opacity=".22"/>')
    o.append(f'<circle class="pulse" cx="{gw[0]}" cy="{gw[1]}" r="26" fill="#4c8dff" fill-opacity=".2" stroke="#4c8dff" stroke-width="2"/>')
    o.append(f'<circle cx="{gw[0]}" cy="{gw[1]}" r="11" fill="#4c8dff"/>')
    o.append('<text x="110" y="620" fill="#7d879e" font-family="monospace" font-size="14">LoRa MESH · 400 ha · 9 km HOP</text>')
    return o


def m_motorctl(r):
    """Rotor with field-oriented control vectors."""
    cx, cy = 480, 340
    o = [f'<circle cx="{cx}" cy="{cy}" r="185" fill="none" stroke="#1e2330" stroke-width="34"/>',
         f'<circle cx="{cx}" cy="{cy}" r="185" fill="none" stroke="url(#ac)" stroke-width="2" stroke-opacity=".6"/>']
    for i in range(12):
        a = i * math.pi / 6
        x1, y1 = cx + math.cos(a) * 168, cy + math.sin(a) * 168
        x2, y2 = cx + math.cos(a) * 202, cy + math.sin(a) * 202
        o.append(f'<line class="pulse d{(i % 6) + 1}" x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#4c8dff" stroke-opacity=".5" stroke-width="7"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="96" fill="#0a0c13" stroke="#4c8dff" stroke-opacity=".45"/>')
    for lbl, a, col in (('Id', -0.5, '#22d3ee'), ('Iq', 1.1, '#f5a524')):
        x2, y2 = cx + math.cos(a) * 140, cy + math.sin(a) * 140
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{col}" stroke-width="3"/>')
        o.append(f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="6" fill="{col}"/>')
        o.append(f'<text x="{x2 + 16:.0f}" y="{y2:.0f}" fill="{col}" font-family="monospace" font-size="15">{lbl}</text>')
    for i, (k, v) in enumerate([('PWM', '20 kHz'), ('EFF', '96%'), ('RIPPLE', '<2%')]):
        y = 230 + i * 62
        o.append(f'<text x="790" y="{y}" fill="#7d879e" font-family="monospace" font-size="13">{k}</text>')
        o.append(f'<text x="790" y="{y + 26}" fill="#eef1f8" font-family="monospace" font-size="24">{xe(v)}</text>')
    return o


def m_coldchain(r):
    """Temperature log staying inside the allowed band."""
    o = ['<rect x="140" y="250" width="920" height="150" fill="#34d399" fill-opacity=".07"/>',
         '<line x1="140" y1="250" x2="1060" y2="250" stroke="#34d399" stroke-opacity=".5" stroke-dasharray="6 5"/>',
         '<line x1="140" y1="400" x2="1060" y2="400" stroke="#34d399" stroke-opacity=".5" stroke-dasharray="6 5"/>',
         '<text x="1070" y="255" fill="#34d399" font-family="monospace" font-size="13">+8°C</text>',
         '<text x="1070" y="405" fill="#34d399" font-family="monospace" font-size="13">+2°C</text>']
    pts = []
    for i in range(160):
        x = 140 + i * 5.75
        v = 325 + math.sin(i / 11) * 34 + math.sin(i / 3.3) * 9
        if 96 < i < 108:
            v = 325 - 90 + (i - 96) * 6
        pts.append(f'{x:.0f},{v:.0f}')
    o.append(f'<polyline class="draw" points="{" ".join(pts)}" fill="none" stroke="url(#ac)" stroke-width="2.2"/>')
    o.append('<circle class="pulse" cx="700" cy="235" r="9" fill="#f5a524"/>')
    o.append('<text x="716" y="222" fill="#f5a524" font-family="monospace" font-size="13">EXCURSION LOGGED</text>')
    o.append('<text x="140" y="520" fill="#7d879e" font-family="monospace" font-size="14">90-DAY LOG · GxP AUDIT TRAIL · NFC READOUT</text>')
    return o


def m_hmipanel(r):
    """The HMI screen itself: glanceable tiles."""
    o = ['<rect x="150" y="120" width="900" height="440" rx="18" fill="#0a0c13" stroke="#1e2330" stroke-width="3"/>',
         '<rect x="150" y="120" width="900" height="54" rx="18" fill="#10131c"/>',
         '<circle class="pulse" cx="186" cy="147" r="9" fill="#34d399"/>',
         '<text x="210" y="153" fill="#eef1f8" font-family="monospace" font-size="15">LINE 3 — RUNNING</text>']
    for i in range(3):
        for j in range(2):
            x, y = 180 + i * 292, 200 + j * 172
            o.append(f'<rect x="{x}" y="{y}" width="262" height="148" rx="12" fill="#10131c" stroke="#4c8dff" stroke-opacity=".28"/>')
            o.append(f'<text x="{x + 20}" y="{y + 34}" fill="#7d879e" font-family="monospace" font-size="12">METRIC {i * 2 + j + 1}</text>')
            o.append(f'<text x="{x + 20}" y="{y + 86}" fill="#eef1f8" font-family="monospace" font-size="38">{r.randint(12, 98)}</text>')
            wv = r.randint(40, 220)
            o.append(f'<rect x="{x + 20}" y="{y + 108}" width="222" height="6" rx="3" fill="#1e2330"/>')
            o.append(f'<rect class="pulse d{(i + j) % 6 + 1}" x="{x + 20}" y="{y + 108}" width="{wv}" height="6" rx="3" fill="url(#ac)"/>')
    o.append('<text x="150" y="608" fill="#7d879e" font-family="monospace" font-size="14">2 TAPS TO ANY TASK · −54% OPERATOR ERRORS</text>')
    return o


# ── software
def m_fleetops(r):
    """Plant floor in perspective with live device dots."""
    o = []
    for i in range(9):
        t = i / 8
        y = 250 + t * 300
        inset = 120 - t * 100
        o.append(f'<line x1="{120 + inset}" y1="{y:.0f}" x2="{1080 - inset}" y2="{y:.0f}" stroke="#4c8dff" stroke-opacity="{.06 + t * .12:.2f}"/>')
    for i in range(11):
        t = i / 10
        o.append(f'<line x1="{240 + t * 720:.0f}" y1="250" x2="{120 + t * 960:.0f}" y2="550" stroke="#4c8dff" stroke-opacity=".08"/>')
    for _ in range(38):
        t = r.random()
        y = 255 + t * 290
        inset = 118 - t * 98
        x = r.uniform(125 + inset, 1075 - inset)
        col = r.choice(['#34d399', '#34d399', '#4c8dff', '#f5a524'])
        sz = 3 + t * 4
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{sz:.1f}" fill="{col}" fill-opacity=".9"/>')
        o.append(f'<circle class="pulse d{int(t * 6) % 6 + 1}" cx="{x:.0f}" cy="{y:.0f}" r="{sz * 3:.1f}" fill="{col}" fill-opacity=".10"/>')
    o.append('<rect x="120" y="120" width="250" height="86" rx="12" fill="#0a0c13" stroke="#4c8dff" stroke-opacity=".4"/>')
    o.append('<text x="140" y="152" fill="#7d879e" font-family="monospace" font-size="12">LIVE DEVICES</text>')
    o.append('<text x="140" y="192" fill="#eef1f8" font-family="monospace" font-size="34">12,004</text>')
    o.append('<text x="820" y="152" fill="#7d879e" font-family="monospace" font-size="12">LATENCY</text>')
    o.append('<text x="820" y="192" fill="#22d3ee" font-family="monospace" font-size="34">&lt;90ms</text>')
    return o


def m_calibrator(r):
    """Serial console mid-calibration."""
    o = ['<rect x="150" y="130" width="900" height="420" rx="14" fill="#04050a" stroke="#1e2330" stroke-width="2"/>',
         '<rect x="150" y="130" width="900" height="40" rx="14" fill="#10131c"/>']
    for i, c in enumerate(['#ff5f57', '#febc2e', '#28c840']):
        o.append(f'<circle cx="{180 + i * 22}" cy="150" r="6" fill="{c}"/>')
    o.append('<text x="600" y="155" fill="#7d879e" font-family="monospace" font-size="13" text-anchor="middle">COM3 · 115200 8N1</text>')
    lines = [('$ forge calibrate --port COM3', '#8b5cf6'),
             ('▸ handshake ................ ok', '#7d879e'),
             ('▸ read factory offsets ..... ok', '#7d879e'),
             ('▸ zero-point sweep ......... ok', '#7d879e'),
             ('▸ gain @ 25°C .............. 1.0042', '#22d3ee'),
             ('▸ write EEPROM ............. ok', '#7d879e'),
             ('✓ board 4417 calibrated in 5m41s', '#34d399')]
    for i, (t, c) in enumerate(lines):
        o.append(f'<text x="180" y="{212 + i * 42}" fill="{c}" font-family="monospace" font-size="17">{t}</text>')
    o.append('<rect class="blink" x="180" y="{}" width="11" height="20" fill="#34d399" fill-opacity=".85"/>'.format(212 + 7 * 42 - 15))
    o.append('<text x="150" y="600" fill="#7d879e" font-family="monospace" font-size="14">TAURI + RUST · 4.2 MB INSTALLER</text>')
    return o


def m_fieldapp(r):
    """Phone emitting BLE, pairing with a board."""
    o = ['<rect x="200" y="130" width="230" height="430" rx="30" fill="#0a0c13" stroke="#4c8dff" stroke-opacity=".45" stroke-width="2"/>',
         '<rect x="216" y="164" width="198" height="360" rx="14" fill="#10131c"/>',
         '<rect x="286" y="144" width="58" height="8" rx="4" fill="#1e2330"/>']
    for i in range(4):
        o.append(f'<rect x="234" y="{188 + i * 62}" width="162" height="46" rx="9" fill="#0a0c13" stroke="#4c8dff" stroke-opacity=".25"/>')
        o.append(f'<circle cx="256" cy="{211 + i * 62}" r="7" fill="{"#34d399" if i < 2 else "#1e2330"}"/>')
        o.append(f'<rect x="274" y="{204 + i * 62}" width="{r.randint(60, 104)}" height="7" rx="3" fill="#1e2330"/>')
    o.append('<rect x="234" y="450" width="162" height="42" rx="9" fill="url(#ac)" fill-opacity=".85"/>')
    o.append('<text x="315" y="477" fill="#04050a" font-family="monospace" font-size="14" text-anchor="middle">PROVISION</text>')
    for i in range(4):
        rr = 70 + i * 62
        o.append(f'<path d="M470 345 a {rr} {rr} 0 0 1 0 -0.1" fill="none" stroke="#22d3ee" stroke-opacity="{.5 - i * .1:.2f}" stroke-width="2"/>')
        o.append(f'<circle class="pulse d{i + 1}" cx="450" cy="345" r="{rr}" fill="none" stroke="#22d3ee" stroke-opacity="{.28 - i * .06:.2f}" stroke-dasharray="3 8"/>')
    o.append('<rect x="770" y="250" width="230" height="190" rx="12" fill="#0a0c13" stroke="#34d399" stroke-opacity=".5"/>')
    for i in range(6):
        o.append(f'<rect x="{790 + (i % 3) * 66}" y="{278 + (i // 3) * 66}" width="46" height="46" rx="6" fill="#34d399" fill-opacity=".14" stroke="#34d399" stroke-opacity=".35"/>')
    o.append('<text x="885" y="470" fill="#34d399" font-family="monospace" font-size="14" text-anchor="middle">BLE PAIRED</text>')
    o.append('<text x="200" y="608" fill="#7d879e" font-family="monospace" font-size="14">OFFLINE-FIRST · SQLITE SYNC QUEUE</text>')
    return o


def m_twin(r):
    """Solid machine on one side, wireframe twin on the other."""
    o = ['<line x1="600" y1="110" x2="600" y2="580" stroke="#4c8dff" stroke-opacity=".3" stroke-dasharray="8 8"/>']
    def arm(ox, wire):
        c = '#4c8dff' if not wire else '#8b5cf6'
        op = '.55' if not wire else '.85'
        fill = f'fill="{c}" fill-opacity=".12"' if not wire else 'fill="none"'
        e = []
        e.append(f'<rect x="{ox + 60}" y="420" width="160" height="60" rx="8" {fill} stroke="{c}" stroke-opacity="{op}" stroke-width="2"/>')
        e.append(f'<rect x="{ox + 110}" y="290" width="60" height="140" rx="8" {fill} stroke="{c}" stroke-opacity="{op}" stroke-width="2"/>')
        e.append(f'<rect x="{ox + 130}" y="200" width="150" height="46" rx="8" {fill} stroke="{c}" stroke-opacity="{op}" stroke-width="2" transform="rotate(-24 {ox + 140} 223)"/>')
        e.append(f'<circle cx="{ox + 140}" cy="290" r="16" {fill} stroke="{c}" stroke-opacity="{op}" stroke-width="2"/>')
        if wire:
            for i in range(5):
                e.append(f'<line x1="{ox + 60}" y1="{420 + i * 15}" x2="{ox + 220}" y2="{420 + i * 15}" stroke="{c}" stroke-opacity=".2"/>')
        return e
    o += arm(120, False)
    o += arm(700, True)
    o.append('<text x="255" y="545" fill="#4c8dff" font-family="monospace" font-size="14" text-anchor="middle">PHYSICAL</text>')
    o.append('<text x="835" y="545" fill="#8b5cf6" font-family="monospace" font-size="14" text-anchor="middle">DIGITAL TWIN</text>')
    o.append('<rect class="pulse" x="470" y="300" width="260" height="46" rx="10" fill="#0a0c13" stroke="#22d3ee" stroke-opacity=".55"/>')
    o.append('<text x="600" y="330" fill="#22d3ee" font-family="monospace" font-size="14" text-anchor="middle">OPC UA · 60 fps</text>')
    o.append('<text x="120" y="620" fill="#7d879e" font-family="monospace" font-size="14">1:1 FIDELITY · −70% COMMISSIONING</text>')
    return o


def m_mescore(r):
    """Bounded services and the event bus between them."""
    o = ['<rect x="130" y="330" width="940" height="14" rx="7" fill="#8b5cf6" fill-opacity=".18"/>',
         '<text x="130" y="378" fill="#8b5cf6" font-family="monospace" font-size="13">KAFKA EVENT BUS</text>']
    names = ['ORDERS', 'ROUTING', 'TRACE', 'SHIFTS', 'REPORTS']
    for i, n in enumerate(names):
        x = 150 + i * 186
        up = i % 2 == 0
        y = 170 if up else 420
        o.append(f'<rect x="{x}" y="{y}" width="156" height="94" rx="12" fill="#0a0c13" stroke="#4c8dff" stroke-opacity=".5"/>')
        o.append(f'<text x="{x + 78}" y="{y + 40}" fill="#eef1f8" font-family="monospace" font-size="14" text-anchor="middle">{n}</text>')
        o.append(f'<text x="{x + 78}" y="{y + 64}" fill="#7d879e" font-family="monospace" font-size="11" text-anchor="middle">svc</text>')
        ay = y + 94 if up else y
        o.append(f'<line x1="{x + 78}" y1="{ay}" x2="{x + 78}" y2="337" stroke="#8b5cf6" stroke-opacity=".45" stroke-width="1.6"/>')
        o.append(f'<circle class="pulse d{i + 1}" cx="{x + 78}" cy="337" r="6" fill="#8b5cf6"/>')
    o.append('<text x="130" y="600" fill="#7d879e" font-family="monospace" font-size="14">2.1M EVENTS/DAY · 9 BOUNDED SERVICES</text>')
    return o


def m_cliforge(r):
    o = ['<rect x="150" y="140" width="900" height="400" rx="14" fill="#04050a" stroke="#1e2330" stroke-width="2"/>']
    lines = [('$ forge release --fleet prod --version 3.2.0', '#8b5cf6'),
             ('  building ..................... 8.1s', '#7d879e'),
             ('  signing (ed25519) ............ ok', '#22d3ee'),
             ('  uploading to CDN ............. ok', '#7d879e'),
             ('  canary 5% ▸ 18,412 devices', '#f5a524'),
             ('  ████████████░░░░░░░░  62%', '#4c8dff'),
             ('✓ published v3.2.0 in 12s', '#34d399')]
    for i, (t, c) in enumerate(lines):
        o.append(f'<text x="180" y="{200 + i * 46}" fill="{c}" font-family="monospace" font-size="17">{t}</text>')
    o.append('<text x="150" y="590" fill="#7d879e" font-family="monospace" font-size="14">GO CLI · SEMVER ENFORCED · AUTO ROLLBACK</text>')
    return o


def m_arservice(r):
    """AR overlay: machine outline with callouts."""
    o = ['<rect x="150" y="130" width="900" height="420" rx="16" fill="#0a0c13" stroke="#1e2330" stroke-width="2"/>']
    o.append('<path d="M380 460 L380 260 L560 220 L740 260 L740 460 Z" fill="#4c8dff" fill-opacity=".07" stroke="#4c8dff" stroke-opacity=".4" stroke-width="2"/>')
    o.append('<rect x="440" y="300" width="120" height="90" rx="8" fill="none" stroke="#4c8dff" stroke-opacity=".35"/>')
    for i, (px, py, lbl) in enumerate([(470, 285, 'TERMINAL A'), (620, 350, 'FUSE 3'), (520, 430, 'GROUND')]):
        o.append(f'<circle class="pulse d{i + 1}" cx="{px}" cy="{py}" r="10" fill="none" stroke="#f5a524" stroke-width="2"/>')
        o.append(f'<circle cx="{px}" cy="{py}" r="4" fill="#f5a524"/>')
        lx = 820
        ly = 240 + i * 90
        o.append(f'<path d="M{px + 10} {py} L{lx - 14} {ly}" stroke="#f5a524" stroke-opacity=".5" stroke-dasharray="4 4"/>')
        o.append(f'<rect x="{lx}" y="{ly - 22}" width="188" height="44" rx="8" fill="#10131c" stroke="#f5a524" stroke-opacity=".45"/>')
        o.append(f'<text x="{lx + 16}" y="{ly + 5}" fill="#f5a524" font-family="monospace" font-size="13">{lbl}</text>')
    for cx0, cy0 in ((190, 170), (1010, 170), (190, 510), (1010, 510)):
        dx = 1 if cx0 < 600 else -1
        dy = 1 if cy0 < 340 else -1
        o.append(f'<path d="M{cx0} {cy0 + 30 * dy} L{cx0} {cy0} L{cx0 + 30 * dx} {cy0}" fill="none" stroke="#22d3ee" stroke-width="3"/>')
    o.append('<text x="150" y="600" fill="#7d879e" font-family="monospace" font-size="14">ARCORE · MARKER-LESS · −43% REPAIR TIME</text>')
    return o


def m_shopfloor(r):
    o = []
    tiles = [('OEE', '87%', '#34d399'), ('OUTPUT', '1,240', '#4c8dff'),
             ('DOWNTIME', '4m', '#f5a524'), ('SCRAP', '0.8%', '#22d3ee')]
    for i, (k, v, c) in enumerate(tiles):
        x = 130 + (i % 2) * 480
        y = 150 + (i // 2) * 220
        o.append(f'<rect x="{x}" y="{y}" width="450" height="190" rx="16" fill="#0a0c13" stroke="{c}" stroke-opacity=".3" stroke-width="2"/>')
        o.append(f'<text x="{x + 30}" y="{y + 46}" fill="#7d879e" font-family="monospace" font-size="16">{k}</text>')
        o.append(f'<text class="pulse d{i + 1}" x="{x + 30}" y="{y + 142}" fill="{c}" font-family="monospace" font-size="72">{v}</text>')
    o.append('<text x="130" y="622" fill="#7d879e" font-family="monospace" font-size="14">READABLE AT 6 METRES · 24/7</text>')
    return o


def m_simgame(r):
    """Simulator viewport with horizon and HUD."""
    o = ['<rect x="150" y="130" width="900" height="420" rx="14" fill="#04050a" stroke="#1e2330" stroke-width="2"/>']
    for i in range(12):
        t = i / 11
        y = 330 + t * t * 210
        o.append(f'<line x1="{150 + t * 60}" y1="{y:.0f}" x2="{1050 - t * 60}" y2="{y:.0f}" stroke="#8b5cf6" stroke-opacity="{.05 + t * .2:.2f}"/>')
    for i in range(13):
        t = i / 12
        o.append(f'<line x1="600" y1="330" x2="{150 + t * 900:.0f}" y2="550" stroke="#8b5cf6" stroke-opacity=".12"/>')
    o.append('<line class="pulse" x1="150" y1="330" x2="1050" y2="330" stroke="#22d3ee" stroke-opacity=".45" stroke-width="2"/>')
    o.append('<rect x="480" y="250" width="220" height="80" rx="6" fill="#4c8dff" fill-opacity=".1" stroke="#4c8dff" stroke-opacity=".5" stroke-width="2"/>')
    o.append('<rect x="180" y="160" width="200" height="70" rx="8" fill="#0a0c13" fill-opacity=".8" stroke="#22d3ee" stroke-opacity=".35"/>')
    o.append('<text x="198" y="188" fill="#7d879e" font-family="monospace" font-size="12">SCENARIO</text>')
    o.append('<text x="198" y="216" fill="#22d3ee" font-family="monospace" font-size="17">BEARING FAIL</text>')
    o.append('<text x="820" y="188" fill="#7d879e" font-family="monospace" font-size="12">FPS</text>')
    o.append('<text x="820" y="216" fill="#34d399" font-family="monospace" font-size="17">60</text>')
    o.append('<text x="150" y="600" fill="#7d879e" font-family="monospace" font-size="14">14 FAILURE SCENARIOS · WEBGL · NO INSTALL</text>')
    return o


def m_partsdb(r):
    o = ['<rect x="130" y="140" width="940" height="52" rx="8" fill="#10131c"/>']
    cols = ['MPN', 'STOCK', 'LEAD', 'STATUS']
    for i, c in enumerate(cols):
        o.append(f'<text x="{170 + i * 232}" y="173" fill="#7d879e" font-family="monospace" font-size="14">{c}</text>')
    for row in range(7):
        y = 210 + row * 54
        o.append(f'<rect x="130" y="{y}" width="940" height="46" rx="6" fill="{"#0a0c13" if row % 2 == 0 else "#080a11"}"/>')
        o.append(f'<text x="170" y="{y + 30}" fill="#eef1f8" font-family="monospace" font-size="14">STM32{r.choice("FGLH")}{r.randint(100,779)}</text>')
        o.append(f'<text x="402" y="{y + 30}" fill="#b7bfd2" font-family="monospace" font-size="14">{r.randint(0, 9800):,}</text>')
        o.append(f'<text x="634" y="{y + 30}" fill="#b7bfd2" font-family="monospace" font-size="14">{r.randint(2, 42)}w</text>')
        st, c = r.choice([('ACTIVE', '#34d399'), ('ACTIVE', '#34d399'), ('NRND', '#f5a524'), ('EOL', '#f87171')])
        o.append(f'<rect x="866" y="{y + 12}" width="92" height="24" rx="12" fill="{c}" fill-opacity=".14"/>')
        o.append(f'<text x="912" y="{y + 29}" fill="{c}" font-family="monospace" font-size="12" text-anchor="middle">{st}</text>')
    o.append('<text x="130" y="628" fill="#7d879e" font-family="monospace" font-size="14">40,000 COMPONENTS · 7 SUPPLIER APIs</text>')
    return o


# ── intelligence
def m_defectvision(r):
    """Detection boxes over a surface."""
    o = ['<rect x="150" y="130" width="900" height="420" rx="12" fill="#0a0c13" stroke="#1e2330" stroke-width="2"/>']
    for i in range(30):
        x = 150 + r.random() * 900
        y = 130 + r.random() * 420
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(20, 70):.0f}" fill="#ffffff" fill-opacity=".012"/>')
    boxes = [(300, 220, 120, 90, '0.97'), (620, 330, 90, 70, '0.92'), (830, 200, 110, 80, '0.88'), (450, 420, 80, 65, '0.95')]
    for bx, by, bw, bh, conf in boxes:
        o.append(f'<rect class="pulse d{boxes.index((bx, by, bw, bh, conf)) + 1}" x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#d946ef" fill-opacity=".10" stroke="#d946ef" stroke-width="2.4"/>')
        o.append(f'<rect x="{bx}" y="{by - 26}" width="96" height="24" fill="#d946ef"/>')
        o.append(f'<text x="{bx + 8}" y="{by - 8}" fill="#04050a" font-family="monospace" font-size="13">defect {conf}</text>')
    o.append('<rect x="150" y="130" width="900" height="6" fill="#8b5cf6" fill-opacity=".55">'
              '<animate attributeName="y" values="130;544;130" dur="4.5s" repeatCount="indefinite"/>'
              '</rect>')
    o.append('<text x="150" y="600" fill="#7d879e" font-family="monospace" font-size="14">YOLO @ EDGE · 11ms/FRAME · 99.2% DETECTION</text>')
    return o


def m_predmaint(r):
    """Health trend crossing into a predicted failure window."""
    o = []
    pts, pts2 = [], []
    for i in range(120):
        x = 140 + i * 5.6
        base = 480 - i * 1.6 - (i / 30) ** 3 * 12
        pts.append(f'{x:.0f},{base + math.sin(i / 5) * 9:.0f}')
        if i >= 78:
            pts2.append(f'{x:.0f},{base + math.sin(i / 5) * 9:.0f}')
    o.append('<rect x="580" y="130" width="490" height="420" fill="#d946ef" fill-opacity=".05"/>')
    o.append('<line x1="580" y1="130" x2="580" y2="550" stroke="#d946ef" stroke-opacity=".5" stroke-dasharray="6 5"/>')
    o.append('<text x="596" y="156" fill="#d946ef" font-family="monospace" font-size="13">PREDICTION WINDOW · 14 DAYS</text>')
    o.append(f'<polyline class="draw" points="{" ".join(pts)}" fill="none" stroke="url(#ac)" stroke-width="2.6"/>')
    o.append(f'<polyline class="draw d4" points="{" ".join(pts2)}" fill="none" stroke="#d946ef" stroke-width="2.6" stroke-dasharray="7 5"/>')
    o.append('<line x1="140" y1="500" x2="1070" y2="500" stroke="#f87171" stroke-opacity=".55" stroke-dasharray="5 5"/>')
    o.append('<text x="140" y="524" fill="#f87171" font-family="monospace" font-size="13">FAILURE THRESHOLD</text>')
    o.append('<circle class="pulse" cx="1010" cy="497" r="11" fill="#f87171" fill-opacity=".28"/>')
    o.append('<circle cx="1010" cy="497" r="6" fill="#f87171"/>')
    o.append('<text x="140" y="612" fill="#7d879e" font-family="monospace" font-size="14">XGBOOST · 91% PRECISION · −52% UNPLANNED STOPS</text>')
    return o


def m_tinyanomaly(r):
    """A tiny neural net drawn inside a chip package."""
    o = ['<rect x="380" y="180" width="440" height="330" rx="18" fill="#0a0c13" stroke="#8b5cf6" stroke-opacity=".55" stroke-width="2"/>']
    for i in range(9):
        o.append(f'<rect x="{404 + i * 46}" y="162" width="20" height="20" rx="3" fill="#8b5cf6" fill-opacity=".45"/>')
        o.append(f'<rect x="{404 + i * 46}" y="508" width="20" height="20" rx="3" fill="#8b5cf6" fill-opacity=".45"/>')
    for i in range(6):
        o.append(f'<rect x="362" y="{212 + i * 48}" width="20" height="20" rx="3" fill="#8b5cf6" fill-opacity=".45"/>')
        o.append(f'<rect x="818" y="{212 + i * 48}" width="20" height="20" rx="3" fill="#8b5cf6" fill-opacity=".45"/>')
    layers = [4, 6, 5, 2]
    xs = [452, 560, 668, 762]
    prev = []
    for li, n in enumerate(layers):
        cur = []
        for j in range(n):
            y = 345 - (n - 1) * 26 + j * 52
            cur.append((xs[li], y))
        for (x1, y1) in prev:
            for (x2, y2) in cur:
                o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#d946ef" stroke-opacity=".16"/>')
        for (x, y) in cur:
            o.append(f'<circle class="pulse d{li + 1}" cx="{x}" cy="{y}" r="9" fill="#d946ef" fill-opacity=".8"/>')
        prev = cur
    o.append('<text x="600" y="560" fill="#8b5cf6" font-family="monospace" font-size="14" text-anchor="middle">STM32 · 62 KB MODEL</text>')
    o.append('<text x="150" y="620" fill="#7d879e" font-family="monospace" font-size="14">TINYML · 8ms INFERENCE · ZERO CLOUD CALLS</text>')
    return o


def m_docsassist(r):
    """Question retrieving cited passages."""
    o = ['<rect x="130" y="150" width="330" height="380" rx="12" fill="#0a0c13" stroke="#1e2330"/>']
    for i in range(11):
        o.append(f'<rect x="158" y="{186 + i * 31}" width="{r.randint(140, 274)}" height="8" rx="4" fill="#1e2330"/>')
    for i, y in enumerate([248, 372, 465]):
        o.append(f'<rect class="pulse d{i + 1}" x="152" y="{y - 8}" width="286" height="26" rx="5" fill="#8b5cf6" fill-opacity=".18" stroke="#8b5cf6" stroke-opacity=".5"/>')
        o.append(f'<path d="M440 {y + 5} C 540 {y + 5}, 560 340, 660 340" fill="none" stroke="#8b5cf6" stroke-opacity=".45" stroke-dasharray="4 4"/>')
    o.append('<text x="130" y="580" fill="#7d879e" font-family="monospace" font-size="13">9,000 PAGES INDEXED</text>')
    o.append('<rect x="660" y="230" width="410" height="220" rx="14" fill="#10131c" stroke="#d946ef" stroke-opacity=".5"/>')
    o.append('<text x="686" y="268" fill="#d946ef" font-family="monospace" font-size="13">ANSWER</text>')
    for i in range(4):
        o.append(f'<rect x="686" y="{288 + i * 26}" width="{r.randint(200, 356)}" height="8" rx="4" fill="#2a3142"/>')
    for i in range(3):
        o.append(f'<rect x="{686 + i * 74}" y="400" width="64" height="24" rx="12" fill="#8b5cf6" fill-opacity=".2" stroke="#8b5cf6" stroke-opacity=".45"/>')
        o.append(f'<text x="{718 + i * 74}" y="417" fill="#c4a5ff" font-family="monospace" font-size="11" text-anchor="middle">[{i + 1}]</text>')
    o.append('<text x="660" y="500" fill="#34d399" font-family="monospace" font-size="13">0.4% HALLUCINATION · CITES OR REFUSES</text>')
    return o


def m_yieldopt(r):
    """Optimisation contours with the found optimum."""
    o = []
    for i in range(9):
        rr = 40 + i * 34
        op = .45 - i * .04
        o.append(f'<ellipse cx="620" cy="340" rx="{rr * 1.7:.0f}" ry="{rr:.0f}" fill="none" stroke="#8b5cf6" stroke-opacity="{op:.2f}" transform="rotate(-18 620 340)"/>')
    path = 'M240 540 L330 470 L400 430 L470 400 L530 372 L575 356 L605 346'
    o.append(f'<path class="draw" d="{path}" fill="none" stroke="#d946ef" stroke-width="2.4" stroke-dasharray="6 4"/>')
    for i, (x, y) in enumerate([(240, 540), (400, 430), (530, 372), (605, 346)]):
        o.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#d946ef"/>')
    o.append('<circle class="pulse" cx="620" cy="340" r="14" fill="#34d399" fill-opacity=".3"/>')
    o.append('<circle cx="620" cy="340" r="7" fill="#34d399"/>')
    o.append('<text x="646" y="336" fill="#34d399" font-family="monospace" font-size="14">OPTIMUM +8.4%</text>')
    o.append('<text x="150" y="180" fill="#7d879e" font-family="monospace" font-size="13">TEMP →</text>')
    o.append('<text x="150" y="612" fill="#7d879e" font-family="monospace" font-size="14">340 BATCHES · €1.1M ANNUAL VALUE</text>')
    return o


def m_countvision(r):
    """Segmented parts, each counted."""
    o = ['<rect x="150" y="140" width="900" height="400" rx="14" fill="#0a0c13" stroke="#1e2330" stroke-width="2"/>']
    n = 0
    for row in range(4):
        for col in range(8):
            if r.random() < .12:
                continue
            n += 1
            x = 210 + col * 108 + r.randint(-8, 8)
            y = 200 + row * 92 + r.randint(-6, 6)
            o.append(f'<rect class="pulse d{n % 6 + 1}" x="{x}" y="{y}" width="64" height="52" rx="9" fill="#8b5cf6" fill-opacity=".14" stroke="#8b5cf6" stroke-opacity=".65" stroke-width="1.8"/>')
            o.append(f'<text x="{x + 32}" y="{y + 33}" fill="#c4a5ff" font-family="monospace" font-size="13" text-anchor="middle">{n}</text>')
    o.append(f'<rect x="820" y="560" width="230" height="60" rx="12" fill="#0a0c13" stroke="#34d399" stroke-opacity=".55"/>')
    o.append(f'<text x="935" y="600" fill="#34d399" font-family="monospace" font-size="30" text-anchor="middle">{n} PARTS</text>')
    o.append('<text x="150" y="600" fill="#7d879e" font-family="monospace" font-size="14">99.7% ACCURACY · 0.8s PER BIN</text>')
    return o


def m_n8nops(r):
    """Workflow graph with a decision branch."""
    o = []
    nodes = [(180, 340, 'TRIGGER', '#4c8dff'), (380, 340, 'ENRICH', '#8b5cf6'),
             (580, 340, 'LLM', '#d946ef'), (790, 230, 'AUTO-FIX', '#34d399'),
             (790, 450, 'ESCALATE', '#f5a524'), (1010, 340, 'LOG', '#22d3ee')]
    links = [(0, 1), (1, 2), (2, 3), (2, 4), (3, 5), (4, 5)]
    for a, b in links:
        x1, y1 = nodes[a][0] + 62, nodes[a][1]
        x2, y2 = nodes[b][0] - 62, nodes[b][1]
        o.append(f'<path class="draw d{links.index((a, b)) + 1}" d="M{x1} {y1} C {(x1 + x2) / 2:.0f} {y1}, {(x1 + x2) / 2:.0f} {y2}, {x2} {y2}" fill="none" stroke="#4c8dff" stroke-opacity=".4" stroke-width="2"/>')
    for x, y, lbl, c in nodes:
        o.append(f'<rect x="{x - 62}" y="{y - 32}" width="124" height="64" rx="12" fill="#0a0c13" stroke="{c}" stroke-opacity=".6" stroke-width="2"/>')
        o.append(f'<text x="{x}" y="{y + 6}" fill="{c}" font-family="monospace" font-size="13" text-anchor="middle">{lbl}</text>')
    o.append('<text x="150" y="600" fill="#7d879e" font-family="monospace" font-size="14">n8n · 71% AUTO-HANDLED · 18 WORKFLOWS</text>')
    return o


def m_forecast(r):
    """History plus a forecast cone."""
    o = []
    hist, up, dn = [], [], []
    for i in range(80):
        x = 140 + i * 6.2
        v = 380 + math.sin(i / 7) * 60 + math.sin(i / 2.6) * 18
        hist.append(f'{x:.0f},{v:.0f}')
    for i in range(60):
        x = 636 + i * 7.2
        base = 380 + math.sin((80 + i) / 7) * 60
        sp = i * 1.5
        up.append(f'{x:.0f},{base - sp:.0f}')
        dn.append(f'{x:.0f},{base + sp:.0f}')
    o.append(f'<polygon points="{" ".join(up)} {" ".join(reversed(dn))}" fill="#8b5cf6" fill-opacity=".14"/>')
    o.append(f'<polyline class="draw" points="{" ".join(hist)}" fill="none" stroke="url(#ac)" stroke-width="2.6"/>')
    mid = [f'{636 + i * 7.2:.0f},{380 + math.sin((80 + i) / 7) * 60:.0f}' for i in range(60)]
    o.append(f'<polyline points="{" ".join(mid)}" fill="none" stroke="#d946ef" stroke-width="2.4" stroke-dasharray="7 5"/>')
    o.append('<line x1="636" y1="140" x2="636" y2="560" stroke="#ffffff" stroke-opacity=".18" stroke-dasharray="4 6"/>')
    o.append('<text x="650" y="166" fill="#d946ef" font-family="monospace" font-size="13">FORECAST</text>')
    for i, (lbl, y) in enumerate([('PEAK TARIFF', 230), ('OFF-PEAK', 470)]):
        o.append(f'<line x1="140" y1="{y}" x2="1070" y2="{y}" stroke="#f5a524" stroke-opacity=".22" stroke-dasharray="3 7"/>')
        o.append(f'<text x="1000" y="{y - 8}" fill="#f5a524" font-family="monospace" font-size="12" text-anchor="end">{lbl}</text>')
    o.append('<text x="140" y="612" fill="#7d879e" font-family="monospace" font-size="14">LSTM · 4.7% MAPE · −19% ENERGY COST</text>')
    return o


def m_voicecmd(r):
    """Waveform above, spectrogram below."""
    o = []
    for i in range(96):
        x = 150 + i * 9.4
        a = abs(math.sin(i / 6) * math.cos(i / 2.2)) * 78 + 4
        o.append(f'<rect class="pulse d{i % 6 + 1}" x="{x:.0f}" y="{230 - a:.0f}" width="5" height="{a * 2:.0f}" rx="2.5" fill="url(#ac)" fill-opacity=".8"/>')
    for row in range(9):
        for col in range(48):
            v = abs(math.sin(col / 4 + row / 2) * math.cos(col / 9))
            if v < .12:
                continue
            o.append(f'<rect x="{150 + col * 18.8:.0f}" y="{330 + row * 22}" width="17" height="20" fill="#d946ef" fill-opacity="{v * .55:.2f}"/>')
    o.append('<rect x="820" y="540" width="250" height="52" rx="10" fill="#0a0c13" stroke="#34d399" stroke-opacity=".5"/>')
    o.append('<text x="945" y="573" fill="#34d399" font-family="monospace" font-size="16" text-anchor="middle">"STOP LINE 3"</text>')
    o.append('<text x="150" y="573" fill="#7d879e" font-family="monospace" font-size="14">85 dB TOLERANCE · 96% ACCURACY</text>')
    return o


def m_qcagent(r):
    """Test data compiled into a signed report."""
    o = []
    for i in range(5):
        y = 170 + i * 74
        o.append(f'<rect x="130" y="{y}" width="180" height="54" rx="8" fill="#0a0c13" stroke="#4c8dff" stroke-opacity=".35"/>')
        o.append(f'<text x="150" y="{y + 33}" fill="#7d879e" font-family="monospace" font-size="12">TEST {i + 1:02d} · PASS</text>')
        o.append(f'<path class="draw d{i + 1}" d="M310 {y + 27} C 400 {y + 27}, 420 340, 500 340" fill="none" stroke="#8b5cf6" stroke-opacity=".35"/>')
    o.append('<rect x="500" y="285" width="170" height="110" rx="12" fill="#10131c" stroke="#d946ef" stroke-opacity=".55"/>')
    o.append('<text x="585" y="330" fill="#d946ef" font-family="monospace" font-size="13" text-anchor="middle">AGENT</text>')
    o.append('<text x="585" y="356" fill="#7d879e" font-family="monospace" font-size="11" text-anchor="middle">compile · verify</text>')
    o.append('<path d="M670 340 L740 340" stroke="#8b5cf6" stroke-opacity=".5" stroke-width="2"/>')
    o.append('<rect x="750" y="150" width="320" height="390" rx="12" fill="#0a0c13" stroke="#34d399" stroke-opacity=".45"/>')
    o.append('<text x="778" y="192" fill="#34d399" font-family="monospace" font-size="14">COMPLIANCE REPORT</text>')
    for i in range(9):
        o.append(f'<rect x="778" y="{216 + i * 30}" width="{r.randint(150, 264)}" height="8" rx="4" fill="#1e2330"/>')
    o.append('<rect x="778" y="492" width="120" height="30" rx="6" fill="#34d399" fill-opacity=".18" stroke="#34d399" stroke-opacity=".5"/>')
    o.append('<text x="838" y="512" fill="#34d399" font-family="monospace" font-size="12" text-anchor="middle">SIGNED</text>')
    o.append('<text x="130" y="600" fill="#7d879e" font-family="monospace" font-size="14">2 DAYS → 20 MINUTES · ISO FORMAT</text>')
    return o


# ── ops
def m_tsdb(r):
    """Dense ingest resolving into fast queries."""
    o = []
    for i in range(150):
        x = 140 + i * 6.2
        h = abs(math.sin(i / 9) * math.cos(i / 3.4)) * 130 + 10
        o.append(f'<rect class="pulse d{i % 6 + 1}" x="{x:.0f}" y="{420 - h:.0f}" width="4" height="{h:.0f}" rx="2" fill="#22d3ee" fill-opacity="{.25 + (i % 7) * .07:.2f}"/>')
    o.append('<rect x="140" y="440" width="930" height="3" fill="#22d3ee" fill-opacity=".35"/>')
    for i, (lbl, v) in enumerate([('INGEST', '4B/mo'), ('p95 QUERY', '<800ms'), ('COMPRESSION', '−73%')]):
        x0 = 140 + i * 320
        o.append(f'<rect x="{x0}" y="480" width="280" height="86" rx="12" fill="#0a0c13" stroke="#22d3ee" stroke-opacity=".3"/>')
        o.append(f'<text x="{x0 + 22}" y="{512}" fill="#7d879e" font-family="monospace" font-size="12">{lbl}</text>')
        o.append(f'<text x="{x0 + 22}" y="{548}" fill="#eef1f8" font-family="monospace" font-size="26">{xe(v)}</text>')
    o.append('<text x="140" y="180" fill="#7d879e" font-family="monospace" font-size="14">TIMESCALEDB · HYPERTABLE PARTITIONS</text>')
    return o


def m_k8sedge(r):
    """Edge sites, some offline, all still serving."""
    o = []
    for i in range(8):
        x = 170 + (i % 4) * 240
        y = 200 + (i // 4) * 200
        off = i in (2, 5)
        c = '#f5a524' if off else '#34d399'
        o.append(f'<rect x="{x}" y="{y}" width="180" height="130" rx="14" fill="#0a0c13" stroke="{c}" stroke-opacity=".45" stroke-width="2"/>')
        o.append(f'<text x="{x + 18}" y="{y + 30}" fill="#7d879e" font-family="monospace" font-size="11">SITE {i + 1:02d}</text>')
        for p in range(6):
            px = x + 18 + (p % 3) * 52
            py = y + 46 + (p // 3) * 38
            o.append(f'<rect class="pulse d{p % 6 + 1}" x="{px}" y="{py}" width="44" height="30" rx="5" fill="{c}" fill-opacity=".16" stroke="{c}" stroke-opacity=".38"/>')
        if off:
            o.append(f'<text x="{x + 160}" y="{y + 30}" fill="#f5a524" font-family="monospace" font-size="10" text-anchor="end">OFFLINE</text>')
    o.append('<text x="170" y="600" fill="#7d879e" font-family="monospace" font-size="14">K3s · 40 SITES · NETWORK-PARTITION TOLERANT</text>')
    return o


def m_otapipe(r):
    """Staged rollout waves."""
    o = []
    stages = [('CANARY', 5, '#f5a524'), ('5%', 18, '#4c8dff'), ('25%', 45, '#4c8dff'), ('100%', 100, '#34d399')]
    for i, (lbl, pct, c) in enumerate(stages):
        y = 180 + i * 100
        o.append(f'<text x="140" y="{y + 30}" fill="#7d879e" font-family="monospace" font-size="14">{lbl}</text>')
        o.append(f'<rect x="270" y="{y + 8}" width="700" height="30" rx="15" fill="#10131c"/>')
        o.append(f'<rect x="270" y="{y + 8}" width="{7 * pct}" height="30" rx="15" fill="{c}" fill-opacity=".7">'
                 f'<animate attributeName="width" values="0;{7 * pct}" dur="{1.2 + i * .4:.1f}s" fill="freeze"/></rect>')
        o.append(f'<text x="990" y="{y + 30}" fill="{c}" font-family="monospace" font-size="14">{int(180.12 * pct):,}</text>')
    o.append('<rect x="270" y="560" width="700" height="2" fill="#1e2330"/>')
    o.append('<text x="140" y="612" fill="#7d879e" font-family="monospace" font-size="14">SIGNED OTA · AUTO-ROLLBACK · 0 BRICKED</text>')
    return o


def m_observ(r):
    """Three telemetry layers correlated on one timeline."""
    o = []
    names = ['FIRMWARE', 'SERVICES', 'MACHINES']
    cols = ['#f5a524', '#4c8dff', '#22d3ee']
    for li in range(3):
        y = 200 + li * 130
        o.append(f'<text x="140" y="{y - 16}" fill="{cols[li]}" font-family="monospace" font-size="13">{names[li]}</text>')
        o.append(f'<rect x="140" y="{y}" width="930" height="72" rx="10" fill="#0a0c13" stroke="{cols[li]}" stroke-opacity=".22"/>')
        pts = []
        for i in range(90):
            x = 150 + i * 10.2
            v = y + 36 + math.sin(i / 6 + li * 2) * 22 + (r.random() - .5) * 8
            pts.append(f'{x:.0f},{v:.0f}')
        o.append(f'<polyline class="draw d{li * 2 + 1}" points="{" ".join(pts)}" fill="none" stroke="{cols[li]}" stroke-width="1.8" stroke-opacity=".75"/>')
    o.append('<line class="blink" x1="700" y1="170" x2="700" y2="560" stroke="#f87171" stroke-width="2" stroke-dasharray="6 5"/>')
    o.append('<rect x="620" y="565" width="170" height="30" rx="6" fill="#f87171" fill-opacity=".16"/>')
    o.append('<text x="705" y="586" fill="#f87171" font-family="monospace" font-size="12" text-anchor="middle">ROOT CAUSE · 4 min</text>')
    o.append('<text x="140" y="628" fill="#7d879e" font-family="monospace" font-size="14">ONE PANE · −71% ALERT NOISE</text>')
    return o


def m_iotsec(r):
    """Key locked in silicon, certificate chain out."""
    o = ['<rect x="180" y="230" width="230" height="230" rx="20" fill="#0a0c13" stroke="#22d3ee" stroke-opacity=".55" stroke-width="2"/>']
    for i in range(6):
        o.append(f'<rect x="{206 + i * 34}" y="212" width="16" height="18" rx="3" fill="#22d3ee" fill-opacity=".4"/>')
        o.append(f'<rect x="{206 + i * 34}" y="460" width="16" height="18" rx="3" fill="#22d3ee" fill-opacity=".4"/>')
    o.append('<rect x="260" y="310" width="70" height="56" rx="8" fill="none" stroke="#34d399" stroke-width="3"/>')
    o.append('<path d="M275 310 v-18 a20 20 0 0 1 40 0 v18" fill="none" stroke="#34d399" stroke-width="3"/>')
    o.append('<circle class="pulse" cx="295" cy="338" r="7" fill="#34d399"/>')
    o.append('<text x="295" y="418" fill="#34d399" font-family="monospace" font-size="13" text-anchor="middle">ATECC608</text>')
    o.append('<text x="295" y="440" fill="#7d879e" font-family="monospace" font-size="11" text-anchor="middle">key never leaves</text>')
    for i in range(3):
        x = 500 + i * 200
        o.append(f'<rect x="{x}" y="290" width="160" height="110" rx="12" fill="#0a0c13" stroke="#4c8dff" stroke-opacity=".4"/>')
        o.append(f'<text x="{x + 80}" y="{330}" fill="#4c8dff" font-family="monospace" font-size="12" text-anchor="middle">{"DEVICE CERT" if i == 0 else "INTERMEDIATE" if i == 1 else "ROOT CA"}</text>')
        for k in range(3):
            o.append(f'<rect x="{x + 20}" y="{344 + k * 16}" width="{r.randint(60, 120)}" height="6" rx="3" fill="#1e2330"/>')
        if i < 2:
            o.append(f'<path d="M{x + 160} 345 L{x + 200} 345" stroke="#4c8dff" stroke-opacity=".5" stroke-width="2"/>')
    o.append('<path d="M410 345 L500 345" stroke="#34d399" stroke-opacity=".6" stroke-width="2"/>')
    o.append('<text x="180" y="560" fill="#7d879e" font-family="monospace" font-size="14">mTLS · CLONED BOARDS CANNOT JOIN</text>')
    return o


def m_hiltest(r):
    """CI loop closing around real silicon."""
    o = ['<rect x="140" y="250" width="200" height="170" rx="14" fill="#0a0c13" stroke="#4c8dff" stroke-opacity=".45"/>',
         '<text x="240" y="290" fill="#4c8dff" font-family="monospace" font-size="13" text-anchor="middle">CI RUNNER</text>']
    for i in range(4):
        o.append(f'<rect x="166" y="{306 + i * 26}" width="148" height="16" rx="4" fill="#1e2330"/>')
        o.append(f'<rect x="166" y="{306 + i * 26}" width="{r.randint(40, 148)}" height="16" rx="4" fill="#4c8dff" fill-opacity=".35"/>')
    o.append('<rect x="500" y="230" width="230" height="210" rx="14" fill="#10131c" stroke="#34d399" stroke-opacity=".5" stroke-width="2"/>')
    o.append('<rect x="556" y="290" width="118" height="90" rx="8" fill="#0a0c13" stroke="#34d399" stroke-opacity=".5"/>')
    for i in range(7):
        o.append(f'<rect x="{540 + i * 22}" y="272" width="10" height="14" rx="2" fill="#34d399" fill-opacity=".5"/>')
        o.append(f'<rect x="{540 + i * 22}" y="384" width="10" height="14" rx="2" fill="#34d399" fill-opacity=".5"/>')
    o.append('<text x="615" y="342" fill="#34d399" font-family="monospace" font-size="13" text-anchor="middle">DUT</text>')
    o.append('<text x="615" y="470" fill="#7d879e" font-family="monospace" font-size="12" text-anchor="middle">real silicon</text>')
    o.append('<rect x="880" y="250" width="190" height="170" rx="14" fill="#0a0c13" stroke="#22d3ee" stroke-opacity=".45"/>')
    o.append('<text x="975" y="290" fill="#22d3ee" font-family="monospace" font-size="13" text-anchor="middle">RESULTS</text>')
    for i in range(4):
        c = '#34d399' if i < 3 else '#f87171'
        o.append(f'<circle cx="912" cy="{318 + i * 26}" r="6" fill="{c}"/>')
        o.append(f'<rect x="928" y="{312 + i * 26}" width="{r.randint(50, 120)}" height="10" rx="5" fill="#1e2330"/>')
    o.append('<path d="M340 335 L500 335" stroke="#4c8dff" stroke-opacity=".55" stroke-width="2"/>')
    o.append('<path d="M730 335 L880 335" stroke="#22d3ee" stroke-opacity=".55" stroke-width="2"/>')
    o.append('<path class="draw" d="M975 420 C 975 520, 240 520, 240 420" fill="none" stroke="#8b5cf6" stroke-opacity=".4" stroke-width="2" stroke-dasharray="6 5"/>')
    o.append('<text x="140" y="600" fill="#7d879e" font-family="monospace" font-size="14">EVERY COMMIT ON REAL HARDWARE · 340 CASES</text>')
    return o


def m_modbuslib(r):
    """A Modbus frame, byte by byte."""
    o = []
    fields = [('ADDR', 1, '#4c8dff'), ('FUNC', 1, '#8b5cf6'), ('DATA', 6, '#22d3ee'), ('CRC', 2, '#34d399')]
    x = 150
    for name, n, c in fields:
        w = n * 92
        o.append(f'<rect class="pulse d{fields.index((name, n, c)) + 1}" x="{x}" y="270" width="{w - 8}" height="94" rx="8" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-opacity=".6" stroke-width="2"/>')
        o.append(f'<text x="{x + (w - 8) / 2:.0f}" y="{304}" fill="{c}" font-family="monospace" font-size="13" text-anchor="middle">{name}</text>')
        o.append(f'<text x="{x + (w - 8) / 2:.0f}" y="{342}" fill="#eef1f8" font-family="monospace" font-size="17" text-anchor="middle">{" ".join(f"{r.randint(0,255):02X}" for _ in range(min(n, 3)))}</text>')
        x += w
    o.append('<text x="150" y="240" fill="#7d879e" font-family="monospace" font-size="14">MODBUS RTU FRAME</text>')
    o.append('<rect x="150" y="420" width="300" height="110" rx="12" fill="#0a0c13" stroke="#1e2330"/>')
    o.append('<text x="176" y="456" fill="#7d879e" font-family="monospace" font-size="12">GITHUB</text>')
    o.append('<text x="176" y="496" fill="#eef1f8" font-family="monospace" font-size="30">★ 1.4k</text>')
    o.append('<text x="500" y="456" fill="#7d879e" font-family="monospace" font-size="12">CONTRIBUTORS</text>')
    o.append('<text x="500" y="496" fill="#eef1f8" font-family="monospace" font-size="30">62</text>')
    o.append('<text x="800" y="456" fill="#7d879e" font-family="monospace" font-size="12">LICENCE</text>')
    o.append('<text x="800" y="496" fill="#34d399" font-family="monospace" font-size="30">MIT</text>')
    return o


def m_docsascode(r):
    """Code on the left, generated diagram on the right, same commit."""
    o = ['<rect x="130" y="150" width="440" height="380" rx="12" fill="#04050a" stroke="#1e2330"/>']
    toks = [('#8b5cf6', 34), ('#22d3ee', 78), ('#7d879e', 120), ('#c3e88d', 60), ('#8b5cf6', 44), ('#7d879e', 150), ('#c3e88d', 92)]
    for i in range(11):
        y = 190 + i * 31
        x = 158
        for c, w in r.sample(toks, 3):
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="9" rx="4" fill="{c}" fill-opacity=".55"/>')
            x += w + 12
    o.append('<text x="130" y="562" fill="#7d879e" font-family="monospace" font-size="13">src/protocol.rs</text>')
    o.append('<path d="M585 340 L640 340" stroke="#34d399" stroke-opacity=".6" stroke-width="2"/>')
    o.append('<text x="612" y="326" fill="#34d399" font-family="monospace" font-size="11" text-anchor="middle">CI</text>')
    o.append('<rect x="655" y="150" width="415" height="380" rx="12" fill="#0a0c13" stroke="#34d399" stroke-opacity=".35"/>')
    boxes = [(700, 200), (860, 200), (700, 330), (860, 330), (780, 440)]
    for i, (bx, by) in enumerate(boxes):
        o.append(f'<rect x="{bx}" y="{by}" width="130" height="62" rx="8" fill="#10131c" stroke="#22d3ee" stroke-opacity=".45"/>')
        o.append(f'<text x="{bx + 65}" y="{by + 37}" fill="#22d3ee" font-family="monospace" font-size="12" text-anchor="middle">node {i + 1}</text>')
    for a, b in [(0, 1), (0, 2), (1, 3), (2, 4), (3, 4)]:
        x1, y1 = boxes[a][0] + 65, boxes[a][1] + 62
        x2, y2 = boxes[b][0] + 65, boxes[b][1]
        o.append(f'<path d="M{x1} {y1} C {x1} {(y1 + y2) / 2:.0f}, {x2} {(y1 + y2) / 2:.0f}, {x2} {y2}" fill="none" stroke="#22d3ee" stroke-opacity=".3"/>')
    o.append('<text x="655" y="562" fill="#7d879e" font-family="monospace" font-size="13">docs/architecture.mmd — generated</text>')
    return o


def m_costcut(r):
    """Spend falling, features flat."""
    o = []
    vals = [100, 97, 92, 78, 66, 54, 45, 41, 39, 39]
    for i, v in enumerate(vals):
        x = 150 + i * 95
        h = v * 3.6
        c = '#22d3ee' if i < 3 else '#34d399'
        o.append(f'<rect x="{x}" y="{500 - h:.0f}" width="62" height="{h:.0f}" rx="6" fill="{c}" fill-opacity="{.25 if i < 3 else .55}">'
                 f'<animate attributeName="height" values="0;{h:.0f}" dur="1.1s" begin="{i * .09:.2f}s" fill="freeze"/>'
                 f'<animate attributeName="y" values="500;{500 - h:.0f}" dur="1.1s" begin="{i * .09:.2f}s" fill="freeze"/></rect>')
    o.append('<line x1="150" y1="500" x2="1090" y2="500" stroke="#1e2330" stroke-width="2"/>')
    o.append('<path d="M181 140 C 400 140, 700 140, 1090 140" fill="none" stroke="#8b5cf6" stroke-opacity=".5" stroke-width="2" stroke-dasharray="6 5"/>')
    o.append('<text x="1080" y="130" fill="#8b5cf6" font-family="monospace" font-size="12" text-anchor="end">FEATURES: UNCHANGED</text>')
    o.append('<text x="150" y="560" fill="#7d879e" font-family="monospace" font-size="14">MONTHLY CLOUD SPEND</text>')
    o.append('<text x="1090" y="560" fill="#34d399" font-family="monospace" font-size="26" text-anchor="end">−61%</text>')
    return o


def m_compliance(r):
    """A checklist that passed first time."""
    o = ['<rect x="330" y="120" width="540" height="440" rx="16" fill="#0a0c13" stroke="#34d399" stroke-opacity=".4" stroke-width="2"/>']
    o.append('<text x="370" y="176" fill="#eef1f8" font-family="monospace" font-size="18">CE / EMC CERTIFICATION</text>')
    o.append('<line x1="370" y1="196" x2="830" y2="196" stroke="#1e2330"/>')
    items = ['Radiated emissions', 'Conducted emissions', 'ESD immunity',
             'Surge immunity', 'Technical file', 'Declaration of conformity']
    for i, it in enumerate(items):
        y = 240 + i * 48
        o.append(f'<circle cx="392" cy="{y - 5}" r="12" fill="#34d399" fill-opacity=".18" stroke="#34d399" stroke-opacity=".6"/>')
        o.append(f'<path class="draw d{i + 1}" d="M386 {y - 5} l5 5 l9 -10" fill="none" stroke="#34d399" stroke-width="2.4" stroke-dasharray="30"/>')
        o.append(f'<text x="418" y="{y}" fill="#b7bfd2" font-family="monospace" font-size="15">{it}</text>')
    o.append('<rect x="370" y="500" width="180" height="38" rx="8" fill="#34d399" fill-opacity=".18" stroke="#34d399" stroke-opacity=".55"/>')
    o.append('<text x="460" y="525" fill="#34d399" font-family="monospace" font-size="14" text-anchor="middle">PASSED · 1st TIME</text>')
    o.append('<text x="330" y="606" fill="#7d879e" font-family="monospace" font-size="14">0 REDESIGN CYCLES</text>')
    return o


MOTIF = {
    'kiln': ('hw', m_kiln), 'vibe': ('hw', m_vibe), 'bottling': ('hw', m_bottling),
    'safeguard': ('hw', m_safeguard), 'gateway': ('hw', m_gateway), 'smartmeter': ('hw', m_smartmeter),
    'agrimesh': ('hw', m_agrimesh), 'motorctl': ('hw', m_motorctl), 'coldchain': ('hw', m_coldchain),
    'hmipanel': ('hw', m_hmipanel),
    'fleetops': ('sw', m_fleetops), 'calibrator': ('sw', m_calibrator), 'fieldapp': ('sw', m_fieldapp),
    'twin': ('sw', m_twin), 'mescore': ('sw', m_mescore), 'cliforge': ('sw', m_cliforge),
    'arservice': ('sw', m_arservice), 'shopfloor': ('sw', m_shopfloor), 'simgame': ('sw', m_simgame),
    'partsdb': ('sw', m_partsdb),
    'defectvision': ('ai', m_defectvision), 'predmaint': ('ai', m_predmaint), 'tinyanomaly': ('ai', m_tinyanomaly),
    'docsassist': ('ai', m_docsassist), 'yieldopt': ('ai', m_yieldopt), 'countvision': ('ai', m_countvision),
    'n8nops': ('ai', m_n8nops), 'forecast': ('ai', m_forecast), 'voicecmd': ('ai', m_voicecmd),
    'qcagent': ('ai', m_qcagent),
    'tsdb': ('ops', m_tsdb), 'k8sedge': ('ops', m_k8sedge), 'otapipe': ('ops', m_otapipe),
    'observ': ('ops', m_observ), 'iotsec': ('ops', m_iotsec), 'hiltest': ('ops', m_hiltest),
    'modbuslib': ('ops', m_modbuslib), 'docsascode': ('ops', m_docsascode), 'costcut': ('ops', m_costcut),
    'compliance': ('ops', m_compliance),
}

# the web domain's ten motifs live in their own module (see _web_covers.py)
import sys                                                   # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _web_covers import build as _build_web                  # noqa: E402
for _pid, _fn in _build_web(xe).items():
    MOTIF[_pid] = ('web', _fn)

manifest = {}
total = 0
for i, (pid, (dom, fn)) in enumerate(MOTIF.items()):
    r = rnd(hash(pid) & 0xffff)
    body = '\n'.join(fn(r))
    svg = head(dom, i) + '\n' + body + '\n' + FOOT
    path = os.path.join(OUT, f'{pid}.svg')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(svg)
    sz = os.path.getsize(path)
    total += sz
    manifest[f'cover-{pid}'] = {'src': f'media/covers/{pid}.svg', 'svg': True, 'aspect': round(W / H, 4)}

# fail loudly rather than shipping an image the browser cannot parse
import xml.etree.ElementTree as ET
bad = []
for pid in MOTIF:
    try:
        ET.parse(os.path.join(OUT, f'{pid}.svg'))
    except Exception as e:
        bad.append((pid, str(e)[:80]))
if bad:
    for pid, e in bad:
        print(f'  INVALID {pid}: {e}')
    raise SystemExit(f'{len(bad)} cover(s) are not well-formed XML')

print(f'{len(MOTIF)} covers · {total / 1024:.0f} KB total · avg {total / len(MOTIF) / 1024:.1f} KB · all valid XML')

# merge into the media manifest
mpath = os.path.join(ROOT, 'media', 'manifest.json')
with open(mpath, encoding='utf-8') as f:
    m = json.load(f)
m = {k: v for k, v in m.items() if not k.startswith('cover-')}
m.update(manifest)
with open(mpath, 'w', encoding='utf-8') as f:
    json.dump(m, f, indent=1)
print('manifest updated')
