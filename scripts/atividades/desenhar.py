"""Desenhos provisórios das atividades (static/atividades/img/*.svg).

Técnica de aquarela (papel creme, contorno marrom, filtro de ondulação), a mesma usada nas
atividades das outras plataformas; os desenhos em si são novos e genéricos: objetos do dia a dia e
elementos da natureza que estão no Dicionário Enawenê-Nawê, sem padrões de trançado, pinturas,
adornos rituais ou qualquer elemento de outro povo (ver CULTURA.md). Ficam como provisórios até
haver desenhos ou fotos feitos com a comunidade.

    python3 scripts/atividades/desenhar.py
"""
import math
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[2]
SAIDA = RAIZ / "static" / "atividades" / "img"

DEFS = """<defs>
<filter id="paper"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="5"/><feColorMatrix values="0 0 0 0 .55  0 0 0 0 .45  0 0 0 0 .35  0 0 0 .06 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="wc" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="9" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/><feGaussianBlur stdDeviation=".5"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="14"/></filter>
<radialGradient id="bg" cx="50%" cy="45%" r="70%"><stop offset="0" stop-color="#fdf9f1"/><stop offset="1" stop-color="#f5ead8"/></radialGradient>
<linearGradient id="madeira" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c8935a"/><stop offset=".5" stop-color="#a8743f"/><stop offset="1" stop-color="#7a4f2a"/></linearGradient>
<linearGradient id="madeiraH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7a4f2a"/><stop offset=".4" stop-color="#b9824a"/><stop offset="1" stop-color="#8a5a30"/></linearGradient>
<linearGradient id="taquara" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#efd9a0"/><stop offset=".5" stop-color="#d9b56e"/><stop offset="1" stop-color="#b48d4a"/></linearGradient>
<radialGradient id="cuia" cx="40%" cy="30%" r="80%"><stop offset="0" stop-color="#b98a52"/><stop offset=".6" stop-color="#8a5c2e"/><stop offset="1" stop-color="#5c3a1c"/></radialGradient>
<radialGradient id="pedra" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#b9b3a8"/><stop offset=".6" stop-color="#8d877c"/><stop offset="1" stop-color="#5f5a52"/></radialGradient>
<linearGradient id="ferro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2e5e8"/><stop offset=".5" stop-color="#a7adb4"/><stop offset="1" stop-color="#6d737b"/></linearGradient>
<radialGradient id="sol" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffe9a0"/><stop offset=".7" stop-color="#f4c048"/><stop offset="1" stop-color="#e09a2a"/></radialGradient>
<radialGradient id="lua" cx="45%" cy="40%" r="60%"><stop offset="0" stop-color="#fffbe8"/><stop offset="1" stop-color="#e4dcb8"/></radialGradient>
<radialGradient id="noite" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#3c4a6e"/><stop offset="1" stop-color="#1f2740"/></radialGradient>
<linearGradient id="folha" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8fbf5a"/><stop offset="1" stop-color="#3f7a32"/></linearGradient>
<linearGradient id="agua" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9cc9e0"/><stop offset="1" stop-color="#4f8db3"/></linearGradient>
</defs>"""

TRACO = 'stroke="#5a4030" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'


def svg(corpo, sombra=(600, 720, 360, 34), fundo="url(#bg)"):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 900" width="1200" height="900">{DEFS}'
         f'<rect width="1200" height="900" fill="{fundo}"/><rect width="1200" height="900" filter="url(#paper)" fill="#fff"/>')
    if sombra:
        cx, cy, rx, ry = sombra
        s += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#8a6a4a" opacity=".16" filter="url(#soft)"/>'
    return s + f'<g filter="url(#wc)" {TRACO}>{corpo}</g></svg>'


def amarra(x, y, w, h, ang=0):
    s = f'<g transform="rotate({ang} {x} {y})"><rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="5" fill="#f1eadb"/>'
    for i in range(5):
        xx = x - w / 2 + (i + .5) * w / 5
        s += f'<path d="M{xx - 3} {y - h / 2} L{xx + 3} {y + h / 2}" stroke="#b9ad97" stroke-width="2" fill="none"/>'
    return s + "</g>"


D = {}

# okoli — flecha: haste lisa de taquara, ponta de madeira, penas lisas
D["okoli"] = svg(
    '<g transform="rotate(-12 600 450)">'
    '<rect x="150" y="440" width="860" height="20" rx="10" fill="url(#taquara)"/>'
    '<path d="M1000 436 L1120 450 L1000 464 Z" fill="url(#madeiraH)"/>'
    '<path d="M160 438 Q240 380 340 436 Z" fill="#e2dccf"/><path d="M160 462 Q240 520 340 464 Z" fill="#cfc6b4"/>'
    + amarra(355, 450, 30, 24) + amarra(990, 450, 30, 24) + '</g>',
    sombra=(600, 640, 430, 24))

# dawati — machado: cabo de madeira e lâmina de ferro
D["dawati"] = svg(
    '<g transform="rotate(-30 600 470)">'
    '<rect x="250" y="440" width="700" height="46" rx="20" fill="url(#madeira)"/>'
    '<path d="M280 452 Q600 444 930 452" fill="none" stroke="#dcae74" stroke-width="6" opacity=".7"/>'
    '<path d="M840 380 L960 380 Q1010 330 1040 300 Q1080 470 1040 640 Q1010 610 960 560 L840 560 Z" fill="url(#ferro)"/>'
    '<path d="M1040 300 Q1080 470 1040 640" fill="none" stroke="#f4f6f8" stroke-width="6"/></g>',
    sombra=(600, 700, 380, 26))

# lolate — cesto com alça, trama simples genérica
linhas = "".join(f'<path d="M{380 + i * 8} {470 + i * 52} Q600 {500 + i * 56} {820 - i * 8} {470 + i * 52}" fill="none" stroke="#a87d43" stroke-width="4"/>' for i in range(5))
verticais = "".join(f'<path d="M{400 + i * 50} 480 L{430 + i * 34} 730" stroke="#b48d4a" stroke-width="3"/>' for i in range(9))
D["lolate"] = svg(
    '<path d="M430 470 Q420 210 600 200 Q780 210 770 470" fill="none" stroke="#7a4f2a" stroke-width="26"/>'
    '<path d="M430 470 Q420 210 600 200 Q780 210 770 470" fill="none" stroke="#c8a064" stroke-width="16"/>'
    '<path d="M360 460 L840 460 L780 740 Q600 780 420 740 Z" fill="#dcbb7c"/>' + linhas + verticais +
    '<ellipse cx="600" cy="460" rx="240" ry="40" fill="#c69e5c"/><ellipse cx="600" cy="462" rx="210" ry="26" fill="#6b4a2a"/>',
    sombra=(600, 750, 280, 30))

# xixa — cuia: meia cabaça vista de lado, com bebida
D["xixa"] = svg(
    '<path d="M300 430 Q310 720 600 730 Q890 720 900 430 Z" fill="url(#cuia)"/>'
    '<ellipse cx="600" cy="430" rx="300" ry="70" fill="#9a6a3a"/>'
    '<ellipse cx="600" cy="432" rx="270" ry="54" fill="#efe2c4"/>'
    '<path d="M380 520 Q400 640 500 690" fill="none" stroke="#e8c896" stroke-width="14" opacity=".35"/>',
    sombra=(600, 730, 320, 30))

# mahesiti — banco de madeira, liso
D["mahesiti"] = svg(
    '<path d="M300 420 Q600 360 900 420 L900 470 Q600 420 300 470 Z" fill="url(#madeira)"/>'
    '<path d="M300 470 Q600 420 900 470 L900 500 Q600 450 300 500 Z" fill="#7a4f2a"/>'
    '<path d="M380 490 L340 720 L420 720 L470 480 Z" fill="url(#madeiraH)"/>'
    '<path d="M820 490 L860 720 L780 720 L730 480 Z" fill="url(#madeiraH)"/>'
    '<path d="M330 418 Q600 368 870 418" fill="none" stroke="#dcae74" stroke-width="6" opacity=".7"/>',
    sombra=(600, 725, 330, 26))

# xixawekase — colher de madeira
D["xixawekase"] = svg(
    '<g transform="rotate(-25 600 460)">'
    '<rect x="160" y="440" width="560" height="40" rx="20" fill="url(#madeira)"/>'
    '<ellipse cx="850" cy="460" rx="170" ry="110" fill="url(#madeira)"/>'
    '<ellipse cx="860" cy="460" rx="130" ry="78" fill="#8a5a30"/>'
    '<path d="M190 450 Q450 444 720 450" fill="none" stroke="#dcae74" stroke-width="6" opacity=".7"/></g>',
    sombra=(600, 670, 420, 26))

# ola — corda enrolada
espiras = "".join(f'<ellipse cx="600" cy="{430 + i * 4}" rx="{300 - i * 42}" ry="{150 - i * 21}" fill="none" stroke="#b8945a" stroke-width="30"/>'
                  f'<ellipse cx="600" cy="{430 + i * 4}" rx="{300 - i * 42}" ry="{150 - i * 21}" fill="none" stroke="#e1c48c" stroke-width="10" stroke-dasharray="18 14"/>' for i in range(6))
D["ola"] = svg(espiras + '<path d="M900 440 Q1000 520 960 640 Q940 700 1010 730" fill="none" stroke="#b8945a" stroke-width="30"/>',
               sombra=(620, 640, 380, 30))

# saili — pedra
D["saili"] = svg(
    '<path d="M330 640 Q300 470 450 390 Q620 310 790 380 Q930 450 900 610 Q880 700 610 710 Q380 715 330 640 Z" fill="url(#pedra)"/>'
    '<path d="M450 430 Q560 380 680 400" fill="none" stroke="#d8d2c6" stroke-width="12" opacity=".6"/>'
    '<path d="M520 560 Q600 600 700 570" fill="none" stroke="#5f5a52" stroke-width="3" opacity=".6"/>',
    sombra=(610, 715, 330, 30))

# netaiti — colar de sementes (genérico, sem enfeites rituais)
contas = "".join(
    f'<circle cx="{600 + 300 * math.sin(a)}" cy="{430 + 300 * math.cos(a)}" r="26" fill="{"#8a4a2a" if i % 2 else "#d9b56e"}"/>'
    for i, a in enumerate([x * math.pi / 14 for x in range(28)]))
D["netaiti"] = svg('<circle cx="600" cy="430" r="300" fill="none" stroke="#6b5a48" stroke-width="5"/>' + contas,
                   sombra=(600, 700, 300, 26))

# kame — sol
raios = "".join(f'<path d="M{600 + 210 * math.cos(a)} {450 + 210 * math.sin(a)} L{600 + 320 * math.cos(a)} {450 + 320 * math.sin(a)}" stroke="#e09a2a" stroke-width="26"/>' for a in [i * math.pi / 6 for i in range(12)])
D["kame"] = svg(raios + '<circle cx="600" cy="450" r="180" fill="url(#sol)"/>', sombra=None)

# kayi — lua (crescente) no céu da noite
D["kayi"] = svg(
    '<path d="M700 200 A260 260 0 1 0 700 700 A200 200 0 1 1 700 200 Z" fill="url(#lua)" stroke="#c9bf96"/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff6d0" stroke="none"/>' for x, y in [(880, 230), (960, 420), (850, 620), (300, 180), (1010, 700)]),
    sombra=None, fundo="url(#noite)")


def estrela(cx, cy, r, cor="#f4c048"):
    pts = " ".join(f"{cx + (r if i % 2 == 0 else r * .42) * math.sin(i * math.pi / 5)},{cy - (r if i % 2 == 0 else r * .42) * math.cos(i * math.pi / 5)}" for i in range(10))
    return f'<polygon points="{pts}" fill="{cor}"/>'


# dolise — estrela
D["dolise"] = svg(estrela(600, 460, 260, "#f6d36a") + estrela(250, 220, 60, "#fff1b8") + estrela(960, 680, 70, "#fff1b8"),
                  sombra=None, fundo="url(#noite)")


def nuvem(x, y, k=1.0, cor="#ffffff"):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-260 60 Q-300 -40 -180 -60 Q-160 -170 -30 -150 Q40 -230 150 -150 Q290 -170 280 -40 Q340 30 260 70 Z" fill="{cor}"/></g>')


# eyowero — nuvem
D["eyowero"] = svg(nuvem(600, 430, 1.4, "#fbfbf8") + nuvem(300, 650, .6, "#f1f1ee"), sombra=None, fundo="url(#agua)")

# takwana — chuva
gotas = "".join(f'<path d="M{x} {y} q-18 40 0 52 q18 -12 0 -52 Z" fill="#4f8db3"/>' for x, y in [(380, 520), (480, 600), (580, 530), (680, 620), (780, 540), (430, 700), (630, 720), (830, 690)])
D["takwana"] = svg(nuvem(600, 360, 1.25, "#c9ccd2") + gotas, sombra=None)

# atakate — árvore
D["atakate"] = svg(
    '<path d="M560 760 L580 470 L620 470 L640 760 Z" fill="url(#madeiraH)"/>'
    '<path d="M600 520 L500 430 M600 560 L700 460" stroke="#7a4f2a" stroke-width="18"/>'
    '<circle cx="600" cy="330" r="190" fill="url(#folha)"/><circle cx="440" cy="420" r="130" fill="url(#folha)"/><circle cx="770" cy="420" r="140" fill="url(#folha)"/>',
    sombra=(600, 770, 260, 26))

# atahiwe — flor
petalas = "".join(f'<ellipse cx="{600 + 95 * math.cos(a)}" cy="{360 + 95 * math.sin(a)}" rx="80" ry="50" transform="rotate({a * 180 / math.pi} {600 + 95 * math.cos(a)} {360 + 95 * math.sin(a)})" fill="#e8746a"/>' for a in [i * math.pi / 3 for i in range(6)])
D["atahiwe"] = svg(
    '<path d="M600 440 Q590 600 610 780" fill="none" stroke="#3f7a32" stroke-width="18"/>'
    '<path d="M605 620 Q700 540 780 600 Q700 660 605 640 Z" fill="url(#folha)"/>'
    + petalas + '<circle cx="600" cy="360" r="60" fill="#f4c048"/>', sombra=(600, 785, 200, 22))

# atahona — folha
D["atahona"] = svg(
    '<g transform="rotate(-20 600 450)"><path d="M250 450 Q600 150 950 450 Q600 750 250 450 Z" fill="url(#folha)"/>'
    '<path d="M220 450 L950 450" stroke="#2f5e26" stroke-width="8"/>'
    + "".join(f'<path d="M{350 + i * 110} 450 L{420 + i * 110} {330 + abs(i - 2.5) * 30}  M{350 + i * 110} 450 L{420 + i * 110} {570 - abs(i - 2.5) * 30}" stroke="#2f5e26" stroke-width="4" fill="none"/>' for i in range(5))
    + '</g>', sombra=(600, 700, 360, 26))

# one — água, rio
ondas = "".join(f'<path d="M150 {y} Q300 {y - 40} 450 {y} T750 {y} T1050 {y}" fill="none" stroke="#e8f3f8" stroke-width="10"/>' for y in (430, 530, 630, 730))
D["one"] = svg('<path d="M0 360 Q600 320 1200 360 L1200 900 L0 900 Z" fill="url(#agua)"/>' + ondas
               + '<path d="M0 360 Q600 320 1200 360" fill="none" stroke="#3f7a32" stroke-width="40"/>', sombra=None)


# ---------- figura das partes do corpo: criança genérica (sem roupa, pintura ou enfeite de povo nenhum) ----------
def corpo_figura():
    pele = "#c08a5e"
    sombra_pele = "#a3714a"
    cabelo = "#2b1d14"
    w, h = 600, 800
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
         f'<defs><radialGradient id="bg" cx="50%" cy="45%" r="70%"><stop offset="0" stop-color="#fdf9f1"/><stop offset="1" stop-color="#f3e6d1"/></radialGradient></defs>'
         f'<rect width="{w}" height="{h}" fill="url(#bg)"/>'
         f'<g stroke="#5a4030" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">'
         # pernas
         f'<path d="M262 470 L250 720 L292 720 L298 480 Z" fill="{pele}"/><path d="M338 470 L350 720 L308 720 L302 480 Z" fill="{pele}"/>'
         f'<path d="M250 720 Q240 748 225 752 L292 752 L292 720 Z" fill="{sombra_pele}"/><path d="M350 720 Q360 748 375 752 L308 752 L308 720 Z" fill="{sombra_pele}"/>'
         # tronco e short simples
         f'<path d="M240 250 Q300 230 360 250 L370 470 L230 470 Z" fill="{pele}"/>'
         f'<path d="M228 420 L372 420 L378 500 L304 500 L300 470 L296 500 L222 500 Z" fill="#c9a96e"/>'
         # braços
         f'<path d="M244 258 Q200 270 190 330 L170 450 L200 455 L222 340 L246 300 Z" fill="{pele}"/>'
         f'<path d="M356 258 Q400 270 410 330 L430 450 L400 455 L378 340 L354 300 Z" fill="{pele}"/>'
         f'<ellipse cx="183" cy="470" rx="20" ry="26" fill="{sombra_pele}"/><ellipse cx="417" cy="470" rx="20" ry="26" fill="{sombra_pele}"/>'
         # pescoço e cabeça
         f'<rect x="282" y="200" width="36" height="50" fill="{sombra_pele}"/>'
         f'<ellipse cx="300" cy="140" rx="78" ry="88" fill="{pele}"/>'
         f'<ellipse cx="222" cy="148" rx="12" ry="20" fill="{sombra_pele}"/><ellipse cx="378" cy="148" rx="12" ry="20" fill="{sombra_pele}"/>'
         f'<path d="M222 130 Q220 50 300 48 Q380 50 378 130 Q360 92 300 90 Q240 92 222 130 Z" fill="{cabelo}"/>'
         f'<ellipse cx="272" cy="145" rx="9" ry="11" fill="#2b1d14"/><ellipse cx="328" cy="145" rx="9" ry="11" fill="#2b1d14"/>'
         f'<path d="M300 150 Q292 172 300 178" fill="none"/>'
         f'<path d="M278 196 Q300 210 322 196" fill="none" stroke="#8a3a2a" stroke-width="5"/>'
         f'<path d="M280 320 Q300 330 320 320" fill="none" stroke="{sombra_pele}" stroke-width="2"/>'
         '</g>')
    return s


# posição (x, y) da parte na figura de 600 x 800
PARTES = [
    ("cabelo", 300, 66), ("testa", 300, 108), ("olho", 328, 145), ("nariz", 300, 168), ("boca", 300, 200),
    ("ouvido", 378, 150), ("pescoco", 300, 228), ("braco", 196, 340), ("mao", 183, 470), ("barriga", 300, 395),
    ("joelho", 272, 600), ("pe", 330, 745),
]


# onde fica o número de cada parte: (lado, y do número)
ROTULOS = {
    "cabelo": ("e", 50), "testa": ("d", 96), "olho": ("d", 146), "nariz": ("e", 172), "boca": ("d", 204),
    "pescoco": ("d", 256), "braco": ("e", 320), "mao": ("e", 470), "barriga": ("d", 372), "pe": ("d", 745),
    "ouvido": ("e", 120), "joelho": ("e", 600),
}


def figura_corpo(ordem):
    """Figura com as partes numeradas na ordem dada (lista de ids), números nas margens."""
    pos = {p: (x, y) for p, x, y in PARTES}
    s = corpo_figura()
    for i, p in enumerate(ordem, 1):
        x, y = pos[p]
        lado, ly = ROTULOS[p]
        lx = 50 if lado == "e" else 550
        s += (f'<line x1="{lx + (22 if lado == "e" else -22)}" y1="{ly}" x2="{x}" y2="{y}" stroke="#A83220" stroke-width="2.5"/>'
              f'<circle cx="{x}" cy="{y}" r="5" fill="#A83220"/>'
              f'<circle cx="{lx}" cy="{ly}" r="22" fill="#fff" stroke="#A83220" stroke-width="3"/>'
              f'<text x="{lx}" y="{ly + 8}" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="22" fill="#2C1810">{i}</text>')
    return s + "</svg>"


ORDEM_CORPO = ["cabelo", "testa", "olho", "nariz", "boca", "pescoco", "braco", "mao", "barriga", "pe"]

if __name__ == "__main__":
    SAIDA.mkdir(parents=True, exist_ok=True)
    for nome, conteudo in D.items():
        (SAIDA / f"{nome}.svg").write_text(conteudo, encoding="utf-8")
    (SAIDA / "corpo.svg").write_text(figura_corpo(ORDEM_CORPO), encoding="utf-8")
    print(len(D) + 1, "desenhos em", SAIDA)
