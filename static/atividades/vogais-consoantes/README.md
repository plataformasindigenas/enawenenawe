# Atividades Enawenê-Nawê — Só as vogais / Só as consoantes

Atividades para crianças com o **alfabeto do Dicionário Enawenê-Nawê** (17 letras: a d e h i k l m n ñ o r s t w x y),
reproduzidas das plataformas Boe Eno Moto (Bororo) e Terena com palavras **só do acervo desta plataforma**.

No site: <https://enawenenawe.terradoc.org/atividades/vogais-consoantes/>.

## As atividades

| Página | O que a criança faz |
|---|---|
| `so-vogais.html` | Vê a imagem e escolhe, entre três, a palavra escrita **só com as vogais** (a, e, i, o e as nasais ã, ẽ, ĩ, õ). Ex.: `_a_e` = kame (sol). |
| `so-consoantes.html` | Vê a imagem e escolhe a palavra escrita **só com as consoantes**. Ex.: `k_m_` = kame. |

- Dois temas: **Objetos e natureza** (18 palavras do Dicionário, com desenhos provisórios) e **Animais** (19 animais da Fauna com o mesmo nome no Dicionário). O tema pode ir no endereço: `so-vogais.html?tema=animais`.
- Rodadas de 8 perguntas; depois do acerto aparece a palavra inteira, o português e, quando há gravação, o botão 🔊.
- **Imprimir ficha**: folha A4 (nome, escola, data; 8 itens) e a folha do gabarito, sempre iguais para o mesmo tema.

## Arquivos

- `dados.js` — vocabulário (gerado por `scripts/atividades/gerar_dados.py`: edite o script).
- `jogo.js` — o jogo e a ficha impressa; `atividades.css` — cores do `CULTURA.md` (fibra de buriti, urucum, urucum amarelo).
- Desenhos: `../img/*.svg`, feitos por `scripts/atividades/desenhar.py`; aquarelas genéricas (`../img/*.jpg`: tucano, cachorro, jacaré, tamanduá, milho, folha) das Atividades da Plataforma Boe Eno Moto; fotos: as da Fauna do site (`static/images/`).
- Áudios: as gravações do site (`static/audio/`), só quando o nome do arquivo corresponde a uma única palavra do Dicionário.

## Cuidados

- Nenhuma palavra, desenho, foto ou cor de outro povo: do código das outras plataformas vem só o funcionamento.
- Nada de conhecimento restrito (rituais, clãs, os mortos), como pede o `CULTURA.md`.
- Pendências: grafias a conferir com professoras e professores Enawenê-Nawê; créditos das fotos da Fauna (`REVISAO-DADOS.md`); desenhos provisórios até haver desenhos ou fotos feitos com a comunidade.
