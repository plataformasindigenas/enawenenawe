/* Plantas usadas nas atividades (pastas 7-8-anos e 9-10-anos).
 * Fonte: data/ethnobotany.yaml (Etnobotânica da Plataforma), só plantas com foto e sem uso ritual no texto.
 * texto / textoPt: a frase de uso em Enawenê-Nawê e a tradução, como estão na Etnobotânica.
 * dic: true quando o Dicionário tem a mesma grafia (kolowali e konohi aparecem lá como kolowaili e konohe).
 * As fotos ainda estão sem autor e licença (REVISAO-DADOS.md). Caminhos a partir de atividades/<pasta>/<atividade>/. */
// Gerado por scripts/atividades/gerar_dados.py: edite o script, não este arquivo.
window.PLANTAS = [
 {
  "id": "007",
  "p": "kolito",
  "pt": "milho",
  "img": "../../../images/ethnobotany_007_kolito.jpg",
  "c": "Etnobotânica da Plataforma Enawenê-Nawê (autor e licença em revisão)",
  "texto": "Kolito wakayalitita laka oloneti ehe, walayalali ehe maokotine, owiro kaheta toweitine",
  "textoPt": "O milho é utilizado no preparo da chicha para nossa alimentação, feito pelas mulheres.",
  "dic": true
 },
 {
  "id": "010",
  "p": "ketese",
  "pt": "mandioca",
  "img": "../../../images/ethnobotany_010_ketese.jpg",
  "c": "Etnobotânica da Plataforma Enawenê-Nawê (autor e licença em revisão)",
  "texto": "",
  "textoPt": "",
  "dic": true
 },
 {
  "id": "003",
  "p": "yodairiro",
  "pt": "cará-roxo",
  "img": "../../../images/ethnobotany_003_yodairiro.jpg",
  "c": "Etnobotânica da Plataforma Enawenê-Nawê (autor e licença em revisão)",
  "texto": "",
  "textoPt": "",
  "dic": true
 },
 {
  "id": "005",
  "p": "hakali",
  "pt": "cará",
  "img": "../../../images/ethnobotany_005_hakali.jpg",
  "c": "Etnobotânica da Plataforma Enawenê-Nawê (autor e licença em revisão)",
  "texto": "Hakali walowatitini kaliwayokotini walokwalixitini kali",
  "textoPt": "O cará é assado pelas mulheres para nossa alimentação.",
  "dic": false
 },
 {
  "id": "006",
  "p": "kolowali",
  "pt": "pequi",
  "img": "../../../images/ethnobotany_006_kolowali.jpg",
  "c": "Etnobotânica da Plataforma Enawenê-Nawê (autor e licença em revisão)",
  "texto": "Kolawali aeñahali, owiro kaheta towetine, one dayoa towahali",
  "textoPt": "A fruta é usada na alimentação, preparada cozida; apenas mulheres fazem.",
  "dic": false
 },
 {
  "id": "012",
  "p": "konohi",
  "pt": "algodão",
  "img": "../../../images/ethnobotany_012_konohi.jpg",
  "c": "Etnobotânica da Plataforma Enawenê-Nawê (autor e licença em revisão)",
  "texto": "konohi wakaylitita laka hokwa ehe, taliti ehe",
  "textoPt": "O algodão é utilizado para confeccionar a rede, e também cocar.",
  "dic": false
 },
 {
  "id": "025",
  "p": "kowatase",
  "pt": "feijão-fava",
  "img": "../../../images/ethnobotany_025_kowatase.jpg",
  "c": "Etnobotânica da Plataforma Enawenê-Nawê (autor e licença em revisão)",
  "texto": "olati kowatase, owiro kaheta towetini ena owana",
  "textoPt": "Somente as mulheres colhem o feijão-fava; são elas que preparam este alimento para os homens.",
  "dic": false
 },
 {
  "id": "015",
  "p": "amayo",
  "pt": "batata-doce",
  "img": "../../../images/ethnobotany_015_amayo.jpg",
  "c": "Etnobotânica da Plataforma Enawenê-Nawê (autor e licença em revisão)",
  "texto": "",
  "textoPt": "",
  "dic": false
 },
 {
  "id": "032",
  "p": "katehe",
  "pt": "cogumelo",
  "img": "../../../images/ethnobotany_032_katehe.jpg",
  "c": "Etnobotânica da Plataforma Enawenê-Nawê (autor e licença em revisão)",
  "texto": "katehe owiro eyotine holi halowatalixene haene",
  "textoPt": "A mulher busca cogumelo para assar e comer.",
  "dic": false
 }
];

/* Frases da Etnobotânica que começam com o nome da planta (falta = o nome; pt = a tradução da Etnobotânica). */
window.PLANTAS_COMPOSTOS = [
 {
  "falta": "kolito",
  "resto": "wakayalitita laka oloneti ehe, walayalali ehe maokotine, owiro kaheta toweitine",
  "pt": "O milho é utilizado no preparo da chicha para nossa alimentação, feito pelas mulheres.",
  "planta": "milho"
 },
 {
  "falta": "hakali",
  "resto": "walowatitini kaliwayokotini walokwalixitini kali",
  "pt": "O cará é assado pelas mulheres para nossa alimentação.",
  "planta": "cará"
 },
 {
  "falta": "konohi",
  "resto": "wakaylitita laka hokwa ehe, taliti ehe",
  "pt": "O algodão é utilizado para confeccionar a rede, e também cocar.",
  "planta": "algodão"
 },
 {
  "falta": "katehe",
  "resto": "owiro eyotine holi halowatalixene haene",
  "pt": "A mulher busca cogumelo para assar e comer.",
  "planta": "cogumelo"
 }
];

/* Frases de exemplo do Dicionário, para montar na ordem certa. */
window.PLANTAS_FRASES = [
 {
  "bor": "nowatoli atakate ereikiona",
  "pt": "Meu cunhado está derrubando uma árvore."
 },
 {
  "bor": "kahaka yowali howana atahewe nowa nolani",
  "pt": "Ontem eu fui buscar a flor."
 },
 {
  "bor": "mamalo tana eyowadane",
  "pt": "A minha mãe foi buscar folha."
 },
 {
  "bor": "nohonani mani nohetalikwanita",
  "pt": "Minha planta morreu na minha roça."
 },
 {
  "bor": "naxekiatowana oxekiali kakwa",
  "pt": "Estou pintando com urucum amarelo."
 }
];
