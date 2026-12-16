"""Gera os arquivos de dados das Atividades (static/atividades/**/*-dados.js e afins).

As atividades reproduzem as das plataformas Boe Eno Moto (Bororo) e Terena, com palavras SÓ do
acervo desta plataforma: data/dictionary.tsv, data/fauna.yaml e data/ethnobotany.yaml. Cada palavra
usada é conferida aqui contra a fonte (o script para se não encontrar). Nada de outro povo entra.
Fica de fora o conhecimento restrito (rituais, clãs, os mortos), como pede o CULTURA.md.

    python3 scripts/atividades/gerar_dados.py
"""
import csv
import json
import pathlib
import random
import unicodedata

import yaml

RAIZ = pathlib.Path(__file__).resolve().parents[2]
ATIV = RAIZ / "static" / "atividades"
N = lambda s: unicodedata.normalize("NFC", s.strip())

DIC = {}
for r in csv.DictReader(open(RAIZ / "data" / "dictionary.tsv", encoding="utf-8"), delimiter="\t"):
    DIC.setdefault(N(r["entry"]).lower(), []).append(r)
FAUNA = {r["id"]: r for r in yaml.safe_load(open(RAIZ / "data" / "fauna.yaml", encoding="utf-8"))}
PLANTAS_ETNO = {r["id"]: r for r in yaml.safe_load(open(RAIZ / "data" / "ethnobotany.yaml", encoding="utf-8"))}
AUDIOS = {p.stem for p in (RAIZ / "static" / "audio").glob("*.webm")}
IMGS = {N(p.name) for p in (RAIZ / "static" / "images").iterdir()}


def dic(palavra):
    """A palavra tem de estar no Dicionário."""
    if N(palavra).lower() not in DIC:
        raise SystemExit(f"não está no Dicionário: {palavra}")
    return N(palavra).lower()


def fauna(fid, palavra=None):
    r = FAUNA[fid]
    nome = N(r["name_indigenous"]).lower()
    if palavra and N(palavra).lower() != nome:
        raise SystemExit(f"fauna {fid}: {palavra} != {nome}")
    img = N(r["pic_link"].split("/")[-1])
    if img not in IMGS:
        raise SystemExit(f"imagem não encontrada: {img}")
    return nome, img


# Gravações do site (static/audio/<português>.webm) que correspondem a UMA só palavra do Dicionário.
# Onde o Dicionário tem duas palavras para o mesmo sentido (boca, braço, verde…) o áudio fica de fora.
AUDIO = {
    "oxekia": "amarelo", "huiratero": "azul", "eyoma": "branco", "kailiti": "nariz", "taliti": "testa",
    "sewaliti": "cabelo", "kaxolo": "cachorro", "dolise": "estrela", "takwana": "chuva", "kame": "sol",
    "ixine": "onca", "alitine": "harpia", "atakate": "arvore", "hoirako": "claro", "mekiako": "escuro",
}
for k, v in AUDIO.items():
    dic(k)
    assert v in AUDIOS, v


def audio(palavra, prefixo):
    return f"{prefixo}audio/{AUDIO[palavra]}.webm" if palavra in AUDIO else None


# ---------- vocabulário ----------
# Desenhos provisórios (scripts/atividades/desenhar.py): palavra do Dicionário -> português
DESENHOS = [
    ("okoli", "flecha"), ("dawati", "machado"), ("lolate", "cesto"), ("xixa", "cuia"), ("mahesiti", "banco"),
    ("xixawekase", "colher"), ("ola", "corda"), ("saili", "pedra"), ("netaiti", "colar"),
    ("kame", "sol"), ("kayi", "lua"), ("dolise", "estrela"), ("takwana", "chuva"), ("atakate", "árvore"),
    ("atahiwe", "flor"), ("eyowero", "nuvem"), ("one", "água, rio"), ("atahona", "folha"),
]
# Aquarelas genéricas (animais e plantas, sem nada próprio de um povo) das Atividades da Plataforma
# Boe Eno Moto, usadas com autorização da coordenação, com o nome do Dicionário Enawenê-Nawê.
AQUARELAS = [("tolikase", "tucano"), ("kaxolo", "cachorro"), ("eyakali", "jacaré"), ("atikioli", "tamanduá-bandeira"),
             ("kolito", "milho"), ("atahona", "folha")]
for p, _ in DESENHOS + AQUARELAS:
    dic(p)
NOMES_FIG = dict(DESENHOS + AQUARELAS)


def arquivo(p):
    for ext in ("jpg", "svg"):
        if (ATIV / "img" / f"{p}.{ext}").exists():
            return f"{p}.{ext}"
    raise SystemExit(f"sem desenho: {p}")

# Animais com foto na Fauna e o mesmo nome no Dicionário (id da Fauna, palavra, português)
ANIMAIS = [
    (95, "akioli", "jabuti"), (4, "alitine", "gavião-real"), (1, "tahoto", "queixada"),
    (17, "atikioli", "tamanduá-bandeira"), (31, "olotawa", "papagaio"), (58, "wakowa", "acauã"),
    (84, "akola", "escorpião"), (87, "torilori", "abelha"), (92, "menese", "sucuri"),
    (93, "xaweyali", "caititu"), (94, "kolixihi", "caxinguelê"), (103, "wayokwata", "joaninha"),
    (105, "wotohõ", "macaco zogue-zogue"), (106, "xihiya", "jacamim"), (107, "yahõ", "jaú"),
    (109, "halila", "tucunaré"), (115, "kayali", "pacu"), (113, "kolohi", "calango bico-doce"),
    (110, "hoserese", "coruja-buraqueira"),
]
for fid, p, _ in ANIMAIS:
    fauna(fid, p)
    dic(p)


def animal(fid, p, pt, pref):
    _, img = fauna(fid, p)
    return {"palavra": p, "pt": pt, "img": f"{pref}images/{img}", "fauna_id": fid}


def desenho(p, pref):
    return {"palavra": p, "pt": NOMES_FIG[p], "img": f"{pref}atividades/img/{arquivo(p)}"}


def escreve(rel, cabecalho, corpo):
    caminho = ATIV / rel
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(cabecalho + "\n// Gerado por scripts/atividades/gerar_dados.py: edite o script, não este arquivo.\n" + corpo + "\n", encoding="utf-8")


js = lambda o: json.dumps(o, ensure_ascii=False, indent=1)

ALFABETO = ["a", "d", "e", "h", "i", "k", "l", "m", "n", "ñ", "o", "r", "s", "t", "w", "x", "y"]
VOGAIS = ["a", "e", "i", "o", "ã", "ẽ", "ĩ", "õ"]

# ---------- vogais e consoantes ----------
temas = {
    "objetos": {"titulo": "Objetos e natureza", "itens": [
        {**desenho(p, "../../"), "audio": audio(p, "../../")} for p, _ in DESENHOS]},
    "animais": {"titulo": "Animais", "itens": [
        {**animal(fid, p, pt, "../../"), "audio": audio(p, "../../")} for fid, p, pt in ANIMAIS] + [
        {**desenho(p, "../../"), "audio": audio(p, "../../")} for p in ("tolikase", "kaxolo", "eyakali")]},
}
escreve("vogais-consoantes/dados.js",
        "/* Atividades Enawenê-Nawê — vocabulário de \"Só as vogais\" e \"Só as consoantes\".\n"
        " * Objetos e natureza: palavras do Dicionário desta plataforma, com desenhos provisórios (atividades/img).\n"
        " * Animais: Fauna desta plataforma (fotos do site), só os que têm o mesmo nome no Dicionário.\n"
        " * Áudios: gravações do site (static/audio), só onde o sentido corresponde a uma única palavra.\n"
        " * Vogais: a e i o e as nasais ã ẽ ĩ õ (o alfabeto do Dicionário não tem u). Revisar com professores Enawenê-Nawê. */",
        f"const ALFABETO = {json.dumps(ALFABETO, ensure_ascii=False)};\n"
        f"const VOGAIS = {json.dumps(VOGAIS, ensure_ascii=False)};\n"
        "const CONSOANTES = ALFABETO.filter(l => !VOGAIS.includes(l));\n\n"
        f"const TEMAS = {js(temas)};")

# ---------- alfabeto (vídeo) ----------
ALFA = {
    "a": [("animal", 95, "akioli", "jabuti")], "d": [("desenho", "dolise"), ("desenho", "dawati")],
    "e": [("desenho", "eyakali"), ("desenho", "eyowero")], "h": [("animal", 109, "halila", "tucunaré")],
    "i": [("animal3", 3, "ixine", "onça")], "k": [("desenho", "kaxolo"), ("desenho", "kame")],
    "l": [("desenho", "lolate")], "m": [("animal", 92, "menese", "sucuri")], "n": [("desenho", "netaiti")],
    "ñ": [("fauna", 72, "maña", "jaó")], "o": [("animal", 31, "olotawa", "papagaio")],
    "r": [("animal", 87, "torilori", "abelha")], "s": [("desenho", "saili")],
    "t": [("desenho", "tolikase"), ("animal", 1, "tahoto", "queixada")], "w": [("animal", 103, "wayokwata", "joaninha")],
    "x": [("desenho", "xixa"), ("animal", 106, "xihiya", "jacamim")], "y": [("animal", 107, "yahõ", "jaú")],
}
letras = []
for l in ALFABETO:
    pals = []
    for it in ALFA[l]:
        if it[0] == "desenho":
            d = desenho(it[1], "../../../")
            pals.append({"palavra": d["palavra"], "pt": d["pt"], "imagem": d["img"]})
        elif it[0] == "animal3":  # ixine: Dicionário "onça"; foto da Fauna 3 (onça-parda)
            dic(it[2]); _, img = fauna(it[1])
            pals.append({"palavra": it[2], "pt": it[3], "imagem": f"../../../images/{img}", "fauna_id": it[1]})
        elif it[0] == "fauna":  # só na Fauna (nenhuma palavra do Dicionário tem ñ no começo)
            _, img = fauna(it[1], it[2])
            pals.append({"palavra": it[2], "pt": it[3], "imagem": f"../../../images/{img}", "fauna_id": it[1]})
        else:
            a = animal(it[1], it[2], it[3], "../../../")
            pals.append({"palavra": a["palavra"], "pt": a["pt"], "imagem": a["img"], "fauna_id": it[1]})
    letras.append({"letra": l, "audio": "", "inicio": None, "palavras": pals})
escreve("7-8-anos/alfabeto/alfabeto-dados.js",
        "// Dados do vídeo do alfabeto Enawenê-Nawê (17 letras do Dicionário desta plataforma; veja CULTURA.md).",
        "window.ALFABETO = " + js({
            "titulo": "Alfabeto Enawenê-Nawê",
            "nota": "Para usar gravações da aldeia: coloque o arquivo em audio/ e escreva o nome no campo \"audio\" da letra. Gravações só com consentimento da comunidade.",
            "cancao": "", "letras": letras}) + ";")

# ---------- ligue (desenhos e fotos) ----------
LIGUE = ["kame", "kayi", "dolise", "takwana", "atakate", "atahona", "okoli", "lolate", "xixa", "saili",
         "tolikase", "kaxolo", "eyakali", "atikioli", "kolito"]
lig = [{"palavra": p, "pt": NOMES_FIG[p], "img": f"../atividades/img/{arquivo(p)}"} for p in LIGUE]
lig += [{"palavra": p, "pt": pt, "img": f"../images/{fauna(fid, p)[1]}"} for fid, p, pt in [(31, "olotawa", "papagaio")]]
escreve("7-8-anos/imagens/imagens-dados.js",
        "// Desenhos e fotos com o nome Enawenê-Nawê (Dicionário e Fauna). Caminhos a partir da pasta 7-8-anos/.",
        "window.DESENHOS = " + js([{**x, "img": "../" + x["img"]} for x in lig]) + ";")

# ---------- jogo da memória ----------
MEM = [a for a in ANIMAIS if a[1] not in ("kolohi", "hoserese", "wakowa")][:16]
escreve("7-8-anos/jogo-memoria/memoria-dados.js",
        "// Jogo da memória Enawenê-Nawê: 16 animais da Fauna desta plataforma com o mesmo nome no Dicionário.",
        "window.MEMORIA = " + js([{**animal(fid, p, pt, "../../../")} for fid, p, pt in MEM]) + ";")

# ---------- partes do corpo ----------
CORPO = [("cabelo", "sewaliti"), ("testa", "taliti"), ("olho", "edose"), ("nariz", "kailiti"), ("boca", "kanase"),
         ("pescoço", "heñoti"), ("braço", "ekano"), ("mão", "wesekoti"), ("barriga", "yonase"), ("pé", "kexeti")]
VARIANTES = {"kanase": "kanaseti", "heñoti": "ihino", "ekano": "ikiano", "kexeti": "ikixi"}
parts = []
for pt, p in CORPO:
    dic(p)
    v = VARIANTES.get(p)
    if v:
        dic(v)
    parts.append({"pt": pt, "palavra": p, "aceita": [p] + ([v] if v else []), "audio": audio(p, "../../../")})
escreve("7-8-anos/partes-do-corpo/quiz.js",
        "// Partes do corpo em Enawenê-Nawê (Dicionário). A figura é atividades/img/corpo.svg, com os números 1 a 10.\n"
        "// \"aceita\": outras formas que o Dicionário registra para a mesma parte.",
        "export const parts = " + js(parts) + ";")

# ---------- cores ----------
CORES = [("alakaxi", "vermelho", "#B71C1C"), ("oxekia", "amarelo", "#F6C445"), ("huiratero", "azul", "#2A7AB9"),
         ("horatero", "verde", "#1B5E20"), ("keya", "preto", "#1F1F20"), ("eyoma", "branco", "#F6F6F6"),
         ("hoirako", "claro", "linear-gradient(135deg, #FFF8D6, #FFE79A)"),
         ("mekiako", "escuro", "linear-gradient(135deg, #2B2B3A, #0E0E16)")]
for p, _, _ in CORES:
    dic(p)
escreve("7-8-anos/cores/cores-dados.js",
        "// Cores em Enawenê-Nawê: [palavra do Dicionário, português, cor, áudio]. O Dicionário também traz\n"
        "// yota (vermelho), kiye (preto) e hotetero (verde); a escolha da forma fica para os professores.",
        "window.CORES = " + js([[p, pt, c, audio(p, "../../../")] for p, pt, c in CORES]) + ";")

# ---------- palavras cruzadas e caça-palavras ----------
TEMAS_PAL = [
    ("Natureza e animais", [("kame", "Sol"), ("kayi", "Lua"), ("dolise", "Estrela"), ("takwana", "Chuva"), ("one", "Água, rio"),
                            ("saili", "Pedra"), ("tolikase", "Tucano"), ("ixine", "Onça"), ("eyakali", "Jacaré"), ("kaxolo", "Cachorro")]),
    ("Corpo humano", [("edose", "Olho"), ("kanase", "Boca"), ("kailiti", "Nariz"), ("ekano", "Braço"), ("kexeti", "Pé"),
                      ("taliti", "Testa"), ("yonase", "Barriga"), ("heñoti", "Pescoço"), ("sewaliti", "Cabelo")]),
    ("Cores", [("alakaxi", "Vermelho"), ("oxekia", "Amarelo"), ("huiratero", "Azul"), ("horatero", "Verde"),
               ("keya", "Preto"), ("eyoma", "Branco")]),
]
for _, ws in TEMAS_PAL:
    for w, _ in ws:
        dic(w)

# Pistas sem português para as crianças: imagem (desenho, aquarela ou foto da Fauna), número da figura
# do corpo (atividades/img/corpo.svg) ou a própria cor. O português fica só para o professor.
_NUM_CORPO = {p: i + 1 for i, (_, p) in enumerate(CORPO)}
_COR = {p: c for p, _, c in CORES}


def pista(w, pref="../../../"):
    if w in _COR:
        return {"cor": _COR[w]}
    if w in _NUM_CORPO:
        return {"num": _NUM_CORPO[w], "img": f"{pref}atividades/img/corpo.svg"}
    if w == "ixine":  # Dicionário "onça"; foto da Fauna 3 (onça-parda), como no alfabeto
        _, img = fauna(3)
        return {"img": f"{pref}images/{img}"}
    return {"img": f"{pref}atividades/img/{arquivo(w)}"}


def cruzada(palavras, tam=12, tentativas=4000, semente=1):
    r = random.Random(semente)
    melhor = None
    for _ in range(tentativas):
        ws = sorted(palavras, key=lambda x: -len(x[0]))
        ws = ws[:1] + r.sample(ws[1:], len(ws) - 1)
        g = [[""] * tam for _ in range(tam)]
        col = []
        def cabe(w, rr, cc, dr, dc):
            cruz = 0
            if not (0 <= rr and 0 <= cc and rr + dr * (len(w) - 1) < tam and cc + dc * (len(w) - 1) < tam):
                return -1
            br, bc = rr - dr, cc - dc
            if 0 <= br < tam and 0 <= bc < tam and g[br][bc]:
                return -1
            ar, ac = rr + dr * len(w), cc + dc * len(w)
            if 0 <= ar < tam and 0 <= ac < tam and g[ar][ac]:
                return -1
            for i, ch in enumerate(w):
                y, x = rr + dr * i, cc + dc * i
                if g[y][x]:
                    if g[y][x] != ch:
                        return -1
                    cruz += 1
                else:
                    for oy, ox in ((dc, dr), (-dc, -dr)):
                        yy, xx = y + oy, x + ox
                        if 0 <= yy < tam and 0 <= xx < tam and g[yy][xx]:
                            return -1
            return cruz
        def poe(w, rr, cc, dr, dc, clue):
            for i, ch in enumerate(w):
                g[rr + dr * i][cc + dc * i] = ch
            col.append({"r": rr, "c": cc, "dr": dr, "dc": dc, "w": w, "clue": clue, "pista": pista(w.lower())})
        w0, c0 = ws[0]
        poe(w0.upper(), tam // 2, (tam - len(w0)) // 2, 0, 1, c0)
        for w, clue in ws[1:]:
            W = w.upper()
            ops = [(cabe(W, rr, cc, dr, dc), rr, cc, dr, dc) for rr in range(tam) for cc in range(tam) for dr, dc in ((0, 1), (1, 0))]
            ops = [o for o in ops if o[0] > 0]
            if ops:
                m = max(o[0] for o in ops)
                _, rr, cc, dr, dc = r.choice([o for o in ops if o[0] == m])
                poe(W, rr, cc, dr, dc, clue)
        if melhor is None or len(col) > len(melhor[1]):
            melhor = ([row[:] for row in g], list(col))
        if len(col) == len(palavras):
            break
    return {"grid": melhor[0], "words": melhor[1]}


cruz = []
for i, (nome, ws) in enumerate(TEMAS_PAL):
    c = cruzada(ws, semente=i + 3)
    cruz.append({"name": nome, **c})
    fora = {w for w, _ in ws} - {x["w"].lower() for x in c["words"]}
    print("cruzadas", nome, len(c["words"]), "de", len(ws), ("(fora: " + ", ".join(sorted(fora)) + ")") if fora else "")
escreve("7-8-anos/palavras-cruzadas/cruzadas-dados.js",
        "// Palavras cruzadas em Enawenê-Nawê: três grades 12 × 12 com palavras do Dicionário desta plataforma.",
        "window.CRUZADAS = " + json.dumps(cruz, ensure_ascii=False) + ";")
escreve("7-8-anos/caca-palavras/caca-dados.js",
        "// Caça-palavras em Enawenê-Nawê. As letras de enchimento saem SÓ do alfabeto do Dicionário (17 letras).",
        "window.CACA = " + js({"alfabeto": "".join(ALFABETO).upper(),
                               "temas": [{"name": n, "words": [[w.upper(), c, pista(w)] for w, c in ws]} for n, ws in TEMAS_PAL]}) + ";")

# ---------- textos para ler, interpretar e traduzir ----------
def etno(pid, texto, pt):
    d = N(PLANTAS_ETNO[pid].get("descriptions_of_use") or "")
    assert N(texto.rstrip(".")).lower()[:20] in d.lower(), (pid, texto)
    return {"txt": texto, "pt": pt}


def exemplo(entrada, frase, pt):
    ex = " ".join(N(r["example_sent"] or "") for r in DIC[dic(entrada)])
    assert N(frase.rstrip(".")).lower() in ex.lower(), (entrada, frase)
    return {"txt": frase, "pt": pt}


TEXTOS = {
    "plantas": {
        "titulo": "Hakali, kolowali, konohi…",
        "tituloPt": "Plantas da roça e da mata",
        "fonte": "Frases bilíngues da Etnobotânica desta plataforma (data/ethnobotany.yaml: cará, pequi, algodão, timbó, cogumelo, feijão-fava). A tradução é a da Etnobotânica.",
        "frases": [
            etno(5, "Hakali walowatitini kaliwayokotini walokwalixitini kali.", "O cará é assado pelas mulheres para nossa alimentação."),
            etno(6, "Kolawali aeñahali, owiro kaheta towetine, one dayoa towahali.", "A fruta do pequi é usada na alimentação, preparada cozida; só as mulheres fazem."),
            etno(12, "Konohi wakaylitita laka hokwa ehe, taliti ehe.", "O algodão é usado para fazer a rede e também o cocar."),
            etno(18, "Akiona akionatahali kakwa.", "O timbó é usado na pescaria."),
            etno(32, "Katehe owiro eyotine holi halowatalixene haene.", "A mulher busca o cogumelo para assar e comer."),
            etno(25, "Olati kowatase, owiro kaheta towetini ena owana.", "As mulheres colhem o feijão-fava e preparam este alimento para os homens."),
        ],
        "perguntas": [
            {"p": "Com que planta se faz a rede?", "palavras": ["konohi", "akiona"], "certa": 0},
            {"p": "Qual frase fala do cará?", "frase": 0},
            {"p": "Qual frase fala da pescaria?", "frase": 3},
            {"p": "Qual frase fala do cogumelo?", "frase": 4},
            {"p": "Qual frase fala do algodão?", "frase": 2},
        ],
    },
    "familia": {
        "titulo": "Ahero, atoli, kekero…",
        "tituloPt": "Frases da família",
        "fonte": "Frases de exemplo do Dicionário desta plataforma (verbetes ahero, atoli, kekero, kayanetoli, deraha e hekwa). A tradução é a do Dicionário.",
        "frases": [
            exemplo("ahero", "Ahero enaweta nato.", "Foi minha avó que me criou."),
            exemplo("atoli", "Atoli nane nodena.", "Vou para a casa do meu avô."),
            exemplo("kekero", "Kekero nani nohatowata.", "Eu fui na casa da minha titia."),
            exemplo("kayanetoli", "Kahaka yowali kayaneto.", "Ontem meu irmão se casou."),
            exemplo("deraha", "Datowa noderahana nodane.", "Amanhã eu vou cantar."),
            exemplo("hekwa", "Kahaka netani hikiowa.", "Ontem meu filho nasceu."),
        ],
        "perguntas": [
            {"p": "Quem criou a pessoa que fala?", "palavras": ["ahero", "kekero"], "certa": 0},
            {"p": "Qual frase fala do avô?", "frase": 1},
            {"p": "Qual frase fala da titia?", "frase": 2},
            {"p": "Qual frase diz o que vai acontecer amanhã?", "frase": 4},
            {"p": "Qual frase fala de um casamento?", "frase": 3},
        ],
    },
}
for t in TEXTOS.values():
    t["frases"] = [{"bor": f["txt"], "pt": f["pt"]} for f in t["frases"]]
escreve("7-8-anos/textos/textos-dados.js",
        "/* Textos para ler, interpretar e traduzir: frases bilíngues da Etnobotânica e exemplos do Dicionário desta\n"
        " * plataforma (os textos do Corpus ainda não têm tradução). O campo \"bor\" guarda a frase em Enawenê-Nawê\n"
        " * (o nome vem do código das outras plataformas). */",
        "const TEXTOS = " + js(TEXTOS) + ";")

# ---------- plantas (7-8 e 9-10) ----------
PLANTAS = [  # (id na Etnobotânica, nome, português, texto em Enawenê-Nawê, tradução da Etnobotânica)
    (7, "kolito", "milho", "Kolito wakayalitita laka oloneti ehe, walayalali ehe maokotine, owiro kaheta toweitine",
     "O milho é utilizado no preparo da chicha para nossa alimentação, feito pelas mulheres."),
    (10, "ketese", "mandioca", "", ""),
    (3, "yodairiro", "cará-roxo", "", ""),
    (5, "hakali", "cará", "Hakali walowatitini kaliwayokotini walokwalixitini kali", "O cará é assado pelas mulheres para nossa alimentação."),
    (6, "kolowali", "pequi", "Kolawali aeñahali, owiro kaheta towetine, one dayoa towahali", "A fruta é usada na alimentação, preparada cozida; apenas mulheres fazem."),
    (12, "konohi", "algodão", "konohi wakaylitita laka hokwa ehe, taliti ehe", "O algodão é utilizado para confeccionar a rede, e também cocar."),
    (25, "kowatase", "feijão-fava", "olati kowatase, owiro kaheta towetini ena owana", "Somente as mulheres colhem o feijão-fava; são elas que preparam este alimento para os homens."),
    (15, "amayo", "batata-doce", "", ""),
    (32, "katehe", "cogumelo", "katehe owiro eyotine holi halowatalixene haene", "A mulher busca cogumelo para assar e comer."),
]
plantas = []
for pid, nome, pt, txt, tpt in PLANTAS:
    r = PLANTAS_ETNO[pid]
    assert N(r["name_indigenous"]).lower() == nome, (pid, nome)
    img = N(r["pic_link"].split("/")[-1])
    assert img in IMGS, img
    if txt:
        assert N(txt).lower()[:20] in N(r["descriptions_of_use"]).lower(), nome
    plantas.append({"id": f"{pid:03d}", "p": nome, "pt": pt, "img": f"../../../images/{img}", "c": "Etnobotânica da Plataforma Enawenê-Nawê (autor e licença em revisão)", "texto": txt, "textoPt": tpt,
                    "dic": nome in DIC})
# Frases da Etnobotânica que começam com o nome da planta: a criança completa o nome que falta.
COMPOSTOS = []
for x in plantas:
    if x["texto"] and x["p"] in ("kolito", "hakali", "konohi", "katehe"):
        primeira, resto = x["texto"].split(" ", 1)
        assert primeira.lower() == x["p"], x["p"]
        COMPOSTOS.append({"falta": x["p"], "resto": resto, "pt": x["textoPt"], "planta": x["pt"]})
FRASES = [  # exemplos do Dicionário para montar na ordem certa
    exemplo("atakate", "nowatoli atakate ereikiona", "Meu cunhado está derrubando uma árvore."),
    exemplo("atahiwe", "kahaka yowali howana atahewe nowa nolani", "Ontem eu fui buscar a flor."),
    exemplo("tiana", "mamalo tana eyowadane", "A minha mãe foi buscar folha."),
    exemplo("mani", "nohonani mani nohetalikwanita", "Minha planta morreu na minha roça."),
    exemplo("oxekia", "naxekiatowana oxekiali kakwa", "Estou pintando com urucum amarelo."),
]
escreve("plantas-dados.js",
        "/* Plantas usadas nas atividades (pastas 7-8-anos e 9-10-anos).\n"
        " * Fonte: data/ethnobotany.yaml (Etnobotânica da Plataforma), só plantas com foto e sem uso ritual no texto.\n"
        " * texto / textoPt: a frase de uso em Enawenê-Nawê e a tradução, como estão na Etnobotânica.\n"
        " * dic: true quando o Dicionário tem a mesma grafia (kolowali e konohi aparecem lá como kolowaili e konohe).\n"
        " * As fotos ainda estão sem autor e licença (REVISAO-DADOS.md). Caminhos a partir de atividades/<pasta>/<atividade>/. */",
        "window.PLANTAS = " + js(plantas) + ";\n\n"
        "/* Frases da Etnobotânica que começam com o nome da planta (falta = o nome; pt = a tradução da Etnobotânica). */\n"
        "window.PLANTAS_COMPOSTOS = " + js(COMPOSTOS) + ";\n\n"
        "/* Frases de exemplo do Dicionário, para montar na ordem certa. */\n"
        "window.PLANTAS_FRASES = " + js([{"bor": f["txt"], "pt": f["pt"]} for f in FRASES]) + ";")
print("ok")

# ---------- 9 e 10 anos: banco de palavras, figuras e lugares ----------
BANCO = {
    "Quando": [("hañikaxaixi", "agora"), ("datowa", "amanhã"), ("herawakali", "dia"), ("mekia", "noite"), ("mahiatanali", "sempre")],
    "Natureza": [("kame", "sol"), ("kayi", "lua"), ("takwana", "chuva"), ("holoti", "vento"), ("dolise", "estrela"),
                 ("one", "água, rio"), ("kaira", "floresta"), ("totehe", "terra"), ("toli", "cachoeira")],
    "Pessoas": [("yodakaware", "criança"), ("owiro", "mulher"), ("ena", "homem"), ("henonari", "amigo"),
                ("mamalo", "mãe"), ("hahali", "pai"), ("ahero", "avó"), ("atoli", "avô")],
    "Ações": [("haolikwa", "dançar"), ("deraha", "cantar"), ("hanehakata", "comer"), ("tera", "beber"), ("awiñolata", "nadar"),
              ("wayoetene", "olhar, ver"), ("asewene", "ouvir"), ("walata", "falar"), ("yatakwari", "correr")],
    "Coisas": [("hakolo", "casa"), ("okoli", "flecha"), ("lolate", "cesto"), ("xixa", "cuia"), ("kohase", "peixe"),
               ("kolito", "milho"), ("ketese", "mandioca"), ("xexixi", "beiju")],
    "Plantas": [("atakate", "árvore"), ("atahona", "folha"), ("atahiwe", "flor"), ("etehari", "raiz"), ("honanesikati", "semente"),
                ("kolito", "milho"), ("ketese", "mandioca"), ("yodairiro", "cará-roxo"), ("ahete", "urucum")],
    "Para dizer": [("awe", "bom"), ("awali", "bonito"), ("awalo", "bonita"), ("kaxata", "muito")],
}
for ws in BANCO.values():
    for w, _ in ws:
        dic(w)
FIG_DES = ["kame", "kayi", "dolise", "takwana", "atakate", "atahiwe", "okoli", "lolate", "xixa", "dawati", "mahesiti", "saili", "one", "eyowero",
           "tolikase", "kaxolo", "eyakali", "kolito", "atahona"]
FIG_ANI = ["akioli", "alitine", "tahoto", "atikioli", "olotawa", "menese", "xaweyali", "wotohõ", "xihiya", "halila", "kayali",
           "torilori", "wayokwata", "hoserese"]
ani = {p: (fid, pt) for fid, p, pt in ANIMAIS}
figs = [{"p": p, "pt": NOMES_FIG[p], "img": f"../../img/{arquivo(p)}"} for p in FIG_DES]
figs += [{"p": p, "pt": ani[p][1], "img": f"../../../images/{fauna(ani[p][0], p)[1]}"} for p in FIG_ANI]
LUGARES = [("kaira", "na floresta"), ("one", "no rio"), ("hetalati", "na roça"), ("hotakiti", "na aldeia"), ("hakolo", "em casa"), ("toli", "na cachoeira")]
for w, _ in LUGARES:
    dic(w)
escreve("9-10-anos/comum/palavras.js",
        "/* Pasta \"Crianças de 9 e 10 anos\" — palavras e figuras usadas em todas as atividades.\n"
        " * Palavras: data/dictionary.tsv (Dicionário Enawenê-Nawê), conferidas pelo script; grafias ainda a revisar\n"
        " * com professoras e professores Enawenê-Nawê. Figuras: desenhos provisórios (atividades/img) e fotos da Fauna\n"
        " * (créditos em revisão). Caminhos das imagens a partir de 9-10-anos/<atividade>/. */",
        "window.BANCO = " + js({k: [list(x) for x in v] for k, v in BANCO.items()}) + ";\n\n"
        "window.FIGURAS = " + js(figs) + ";\n\n"
        "window.LUGARES = " + js([list(x) for x in LUGARES]) + ";")
print("ok 9-10")

# ---------- caderno de atividades (5-6 anos e 7-8 anos) ----------
# Formato das atividades igual ao da Plataforma Boe Eno Moto (que veio do caderno de palavras Terena);
# palavras, letras e desenhos só desta plataforma. Os desenhos de contorno para pintar saem dos desenhos
# e aquarelas de atividades/img com scripts/atividades/gerar_contornos.py.
GRUPO_FIG = {"tolikase": "animais", "kaxolo": "animais", "eyakali": "animais", "atikioli": "animais",
             "kolito": "plantas", "atahona": "plantas", "atahiwe": "plantas", "atakate": "plantas",
             "kame": "natureza", "kayi": "natureza", "dolise": "natureza", "takwana": "natureza", "eyowero": "natureza",
             "one": "natureza", "saili": "natureza"}
CAD_DES = []
for p, pt in list(NOMES_FIG.items()):
    CAD_DES.append({"palavra": dic(p), "pt": pt, "grupo": GRUPO_FIG.get(p, "objetos"), "cor": f"img/{arquivo(p)}",
                    "contorno": f"caderno/contornos/{p}.png"})
_por = {x["palavra"]: x for x in CAD_DES}
# letra -> palavra; sem desenho, a criança desenha no quadro (ñ e r: nenhuma palavra do Dicionário começa com elas)
CAD_ALFA = [("a", "atahona"), ("d", "dolise"), ("e", "eyakali"), ("h", "atahiwe"), ("i", "ixine"), ("k", "kaxolo"),
            ("l", "lolate"), ("m", "mahesiti"), ("n", "netaiti"), ("ñ", "maña"), ("o", "okoli"), ("r", "torilori"),
            ("s", "saili"), ("t", "tolikase"), ("w", "takwana"), ("x", "xixa"), ("y", "eyowero")]
SEM_DESENHO = {"ixine": "onça", "maña": "jaó", "torilori": "abelha"}
cad_alfa = []
for l, p in CAD_ALFA:
    assert l in p, (l, p)
    if p == "maña":
        fauna(72, p)  # só na Fauna
    else:
        dic(p)
    x = _por.get(p)
    cad_alfa.append({"letra": l, "palavra": p, "pt": x["pt"] if x else SEM_DESENHO[p], "contorno": x["contorno"] if x else ""})
assert [l for l, _ in CAD_ALFA] == ALFABETO
_ja = set()
def _grupo(nome, pares):
    ps = []
    for p, pt in pares:
        if p in _ja:
            continue
        _ja.add(p)
        ps.append({"palavra": dic(p), "pt": pt})
    return {"grupo": nome, "palavras": ps}
CAD_GLOS = [
    _grupo("Animais", [(p, NOMES_FIG[p]) for p in ("tolikase", "kaxolo", "eyakali")] + [("ixine", "onça")] +
           [(p, pt) for _, p, pt in ANIMAIS]),
    _grupo("Natureza", BANCO["Natureza"] + [("eyowero", "nuvem"), ("saili", "pedra")]),
    _grupo("Plantas", BANCO["Plantas"]),
    _grupo("Coisas", [(p, NOMES_FIG[p]) for p in NOMES_FIG if GRUPO_FIG.get(p, "objetos") == "objetos"] + BANCO["Coisas"]),
    _grupo("Pessoas", BANCO["Pessoas"] + [("daraitalo", "professora"), ("daraitali", "professor")]),
    _grupo("Fazer", BANCO["Ações"]),
    _grupo("Quando", BANCO["Quando"]),
    _grupo("Cores", [(p, pt) for p, pt, _ in CORES]),
    _grupo("Corpo", [(p, pt) for pt, p in CORPO]),
    _grupo("Para dizer", BANCO["Para dizer"]),
]
escreve("caderno/caderno-dados.js",
        "// Caderno de atividades Enawenê-Nawê: palavras com desenho, alfabeto para cobrir e caderno de palavras.\n"
        "// Palavras do Dicionário (ñ: maña, da Fauna). O português (pt) aparece só no modo professor.\n"
        "// Caminhos a partir de static/atividades/.",
        "".join(f"window.{n} = {js(v)};\n" for n, v in (("CADERNO_DESENHOS", CAD_DES), ("CADERNO_ALFABETO", cad_alfa),
                                                         ("CADERNO_GLOSSARIO", CAD_GLOS))))
print("caderno:", len(CAD_DES), "desenhos,", sum(len(g["palavras"]) for g in CAD_GLOS), "palavras")
