/* Atividades Enawenê-Nawê — vocabulário de "Só as vogais" e "Só as consoantes".
 * Objetos e natureza: palavras do Dicionário desta plataforma, com desenhos provisórios (atividades/img).
 * Animais: Fauna desta plataforma (fotos do site), só os que têm o mesmo nome no Dicionário.
 * Áudios: gravações do site (static/audio), só onde o sentido corresponde a uma única palavra.
 * Vogais: a e i o e as nasais ã ẽ ĩ õ (o alfabeto do Dicionário não tem u). Revisar com professores Enawenê-Nawê. */
// Gerado por scripts/atividades/gerar_dados.py: edite o script, não este arquivo.
const ALFABETO = ["a", "d", "e", "h", "i", "k", "l", "m", "n", "ñ", "o", "r", "s", "t", "w", "x", "y"];
const VOGAIS = ["a", "e", "i", "o", "ã", "ẽ", "ĩ", "õ"];
const CONSOANTES = ALFABETO.filter(l => !VOGAIS.includes(l));

const TEMAS = {
 "objetos": {
  "titulo": "Objetos e natureza",
  "itens": [
   {
    "palavra": "okoli",
    "pt": "flecha",
    "img": "../../atividades/img/okoli.svg",
    "audio": null
   },
   {
    "palavra": "dawati",
    "pt": "machado",
    "img": "../../atividades/img/dawati.svg",
    "audio": null
   },
   {
    "palavra": "lolate",
    "pt": "cesto",
    "img": "../../atividades/img/lolate.svg",
    "audio": null
   },
   {
    "palavra": "xixa",
    "pt": "cuia",
    "img": "../../atividades/img/xixa.svg",
    "audio": null
   },
   {
    "palavra": "mahesiti",
    "pt": "banco",
    "img": "../../atividades/img/mahesiti.svg",
    "audio": null
   },
   {
    "palavra": "xixawekase",
    "pt": "colher",
    "img": "../../atividades/img/xixawekase.svg",
    "audio": null
   },
   {
    "palavra": "ola",
    "pt": "corda",
    "img": "../../atividades/img/ola.svg",
    "audio": null
   },
   {
    "palavra": "saili",
    "pt": "pedra",
    "img": "../../atividades/img/saili.svg",
    "audio": null
   },
   {
    "palavra": "netaiti",
    "pt": "colar",
    "img": "../../atividades/img/netaiti.svg",
    "audio": null
   },
   {
    "palavra": "kame",
    "pt": "sol",
    "img": "../../atividades/img/kame.svg",
    "audio": "../../audio/sol.webm"
   },
   {
    "palavra": "kayi",
    "pt": "lua",
    "img": "../../atividades/img/kayi.svg",
    "audio": null
   },
   {
    "palavra": "dolise",
    "pt": "estrela",
    "img": "../../atividades/img/dolise.svg",
    "audio": "../../audio/estrela.webm"
   },
   {
    "palavra": "takwana",
    "pt": "chuva",
    "img": "../../atividades/img/takwana.svg",
    "audio": "../../audio/chuva.webm"
   },
   {
    "palavra": "atakate",
    "pt": "árvore",
    "img": "../../atividades/img/atakate.svg",
    "audio": "../../audio/arvore.webm"
   },
   {
    "palavra": "atahiwe",
    "pt": "flor",
    "img": "../../atividades/img/atahiwe.svg",
    "audio": null
   },
   {
    "palavra": "eyowero",
    "pt": "nuvem",
    "img": "../../atividades/img/eyowero.svg",
    "audio": null
   },
   {
    "palavra": "one",
    "pt": "água, rio",
    "img": "../../atividades/img/one.svg",
    "audio": null
   },
   {
    "palavra": "atahona",
    "pt": "folha",
    "img": "../../atividades/img/atahona.jpg",
    "audio": null
   }
  ]
 },
 "animais": {
  "titulo": "Animais",
  "itens": [
   {
    "palavra": "akioli",
    "pt": "jabuti",
    "img": "../../images/fauna_095_akioli.jpg",
    "fauna_id": 95,
    "audio": null
   },
   {
    "palavra": "alitine",
    "pt": "gavião-real",
    "img": "../../images/fauna_004_alitine.jpg",
    "fauna_id": 4,
    "audio": "../../audio/harpia.webm"
   },
   {
    "palavra": "tahoto",
    "pt": "queixada",
    "img": "../../images/fauna_001_tahoto.jpg",
    "fauna_id": 1,
    "audio": null
   },
   {
    "palavra": "atikioli",
    "pt": "tamanduá-bandeira",
    "img": "../../images/fauna_017_atikioli.jpg",
    "fauna_id": 17,
    "audio": null
   },
   {
    "palavra": "olotawa",
    "pt": "papagaio",
    "img": "../../images/fauna_031_olotawa.jpg",
    "fauna_id": 31,
    "audio": null
   },
   {
    "palavra": "wakowa",
    "pt": "acauã",
    "img": "../../images/fauna_058_wakowa.jpg",
    "fauna_id": 58,
    "audio": null
   },
   {
    "palavra": "akola",
    "pt": "escorpião",
    "img": "../../images/fauna_084_akola.jpg",
    "fauna_id": 84,
    "audio": null
   },
   {
    "palavra": "torilori",
    "pt": "abelha",
    "img": "../../images/fauna_087_torilori.jpg",
    "fauna_id": 87,
    "audio": null
   },
   {
    "palavra": "menese",
    "pt": "sucuri",
    "img": "../../images/fauna_092_menese.jpg",
    "fauna_id": 92,
    "audio": null
   },
   {
    "palavra": "xaweyali",
    "pt": "caititu",
    "img": "../../images/fauna_093_xaweyali.jpg",
    "fauna_id": 93,
    "audio": null
   },
   {
    "palavra": "kolixihi",
    "pt": "caxinguelê",
    "img": "../../images/fauna_094_kolixihi.jpg",
    "fauna_id": 94,
    "audio": null
   },
   {
    "palavra": "wayokwata",
    "pt": "joaninha",
    "img": "../../images/fauna_103_wayokwata.jpg",
    "fauna_id": 103,
    "audio": null
   },
   {
    "palavra": "wotohõ",
    "pt": "macaco zogue-zogue",
    "img": "../../images/fauna_105_wotohõ.jpg",
    "fauna_id": 105,
    "audio": null
   },
   {
    "palavra": "xihiya",
    "pt": "jacamim",
    "img": "../../images/fauna_106_xihiya.jpg",
    "fauna_id": 106,
    "audio": null
   },
   {
    "palavra": "yahõ",
    "pt": "jaú",
    "img": "../../images/fauna_107_yahõ.jpg",
    "fauna_id": 107,
    "audio": null
   },
   {
    "palavra": "halila",
    "pt": "tucunaré",
    "img": "../../images/fauna_109_halila.jpg",
    "fauna_id": 109,
    "audio": null
   },
   {
    "palavra": "kayali",
    "pt": "pacu",
    "img": "../../images/fauna_115_kayali.jpg",
    "fauna_id": 115,
    "audio": null
   },
   {
    "palavra": "kolohi",
    "pt": "calango bico-doce",
    "img": "../../images/fauna_113_kolohi.jpg",
    "fauna_id": 113,
    "audio": null
   },
   {
    "palavra": "hoserese",
    "pt": "coruja-buraqueira",
    "img": "../../images/fauna_110_hoserese.jpg",
    "fauna_id": 110,
    "audio": null
   },
   {
    "palavra": "tolikase",
    "pt": "tucano",
    "img": "../../atividades/img/tolikase.jpg",
    "audio": null
   },
   {
    "palavra": "kaxolo",
    "pt": "cachorro",
    "img": "../../atividades/img/kaxolo.jpg",
    "audio": "../../audio/cachorro.webm"
   },
   {
    "palavra": "eyakali",
    "pt": "jacaré",
    "img": "../../atividades/img/eyakali.jpg",
    "audio": null
   }
  ]
 }
};
