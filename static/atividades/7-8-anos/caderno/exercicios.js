// Caderno de exercícios (7 a 8 anos) — nove exercícios na tela e em folha A4.
// Mesmo formato do caderno da Plataforma Boe Eno Moto; palavras e desenhos só desta plataforma (caderno-dados.js).
// As crianças Enawenê-Nawê só aprendem o português depois dos 15 anos: nenhum exercício pede português.
// Onde o caderno Bororo usava a tradução, aqui entra o desenho; o "Escreva em Bororo" virou ditado do professor.
(function () {
  const C = window.CADERNO, D = window.CADERNO_DESENHOS, $ = C.$, $$ = C.$$, esc = C.esc, T = C.t;
  const img = (x, contorno) => C.img(contorno ? x.contorno : x.cor);
  const pt = x => `<span class="so-professor pt-professor">${esc(x.pt)}</span>`;
  const banco = itens => `<div class="banco" lang="unk">${C.embaralha(itens).map((x, i) => `<span><b>${i + 1}</b> ${esc(x.palavra)}</span>`).join('')}</div>`;
  const bancoP = itens => `<div class="banco-p" lang="unk">${C.embaralha(itens).map((x, i) => `<span><b>${i + 1}</b> ${esc(x.palavra)}</span>`).join('')}</div>`;
  const conferirBtn = '<p><button class="btn principal" type="button" data-conferir aria-label="Conferir">✓</button></p><p class="retorno" data-retorno></p>';
  const vogais = p => [...p].filter(C.vogal).length;
  const placar = (r, feitos, total) => { r.textContent = feitos === total ? '★ ' + feitos + ' / ' + total : feitos + ' / ' + total; r.classList.toggle('bom', feitos === total); };

  function conferirInputs(el) {
    let certos = 0; const ins = $$('input[data-resp]', el);
    ins.forEach(i => { const ok = C.normal(i.value) === C.normal(i.dataset.resp); i.classList.toggle('certo', ok); i.classList.toggle('errado', !ok && i.value !== ''); if (ok) certos++; });
    placar($('[data-retorno]', el), certos, ins.length);
  }
  function opcoesTela(el) {
    el.addEventListener('click', e => {
      const b = e.target.closest('.opcoes-linha button'); if (!b) return;
      const grupo = b.parentElement; if (grupo.dataset.feito) return;
      if (b.dataset.certa) { b.classList.add('certa'); grupo.dataset.feito = 1; } else b.classList.add('errada');
      const r = $('[data-retorno]', el); if (r) placar(r, $$('.opcoes-linha[data-feito]', el).length, $$('.opcoes-linha', el).length);
    });
  }

  const EX = [
    { id: 'escreva', aba: ['caderno.aba.escreva', 'Escreva o nome'], titulo: ['caderno.titulo.escreva', 'Escreva o nome em Enawenê-Nawê'],
      instr: ['caderno.instr.escreva', 'Olhe o desenho e escreva o nome em Enawenê-Nawê. As palavras estão no quadro.'],
      instrP: ['caderno.instrP.escreva', 'Pinte o desenho e escreva o nome em Enawenê-Nawê. Use as palavras do quadro.'],
      gerar: () => C.amostra(D, 8),
      tela: (el, it) => { el.innerHTML += banco(it) + `<div class="grade-itens">${it.map((x, i) => `<div class="item-ativ"><span class="num">${i + 1}.</span><img class="fig" src="${img(x)}" alt=""><input class="escreve" lang="unk" data-resp="${esc(x.palavra)}" aria-label="nome do desenho ${i + 1}" autocomplete="off" autocapitalize="off" spellcheck="false">${pt(x)}</div>`).join('')}</div>` + conferirBtn; },
      folha: (it, g) => bancoP(it) + `<div class="g4">${it.map((x, i) => `<div class="cel"><span class="n">${i + 1}.</span><img src="${img(x, 1)}" alt=""><div class="linha-p">${g ? `<span class="resp">${esc(x.palavra)}</span>` : ''}</div></div>`).join('')}</div>` },

    { id: 'marque', aba: ['caderno.aba.marque', 'Marque a correta'], titulo: ['caderno.titulo.marque', 'Marque a palavra certa'],
      instr: ['caderno.instr.marque', 'Olhe o desenho e toque no nome certo em Enawenê-Nawê.'],
      instrP: ['caderno.instrP.marque', 'Pinte o desenho e marque o nome certo em Enawenê-Nawê.'],
      gerar: () => C.amostra(D, 8).map(x => ({ x, ops: C.embaralha([x, ...C.distratores(x, D)]) })),
      tela: (el, it) => { el.innerHTML += `<div class="grade-itens">${it.map(({ x, ops }, i) => `<div class="item-ativ"><span class="num">${i + 1}.</span><img class="fig" src="${img(x)}" alt=""><div class="opcoes-linha" lang="unk">${ops.map(o => `<button type="button" ${o === x ? 'data-certa="1"' : ''}>${esc(o.palavra)}</button>`).join('')}</div>${pt(x)}</div>`).join('')}</div><p class="retorno" data-retorno></p>`; opcoesTela(el); },
      folha: (it, g) => `<div class="g4">${it.map(({ x, ops }, i) => `<div class="cel"><span class="n">${i + 1}.</span><img src="${img(x, 1)}" alt=""><div class="opcoes-p" style="flex-direction:column">${ops.map(o => `<span class="${g && o === x ? 'certa' : ''}">${esc(o.palavra)}</span>`).join('')}</div></div>`).join('')}</div>` },

    { id: 'circule', aba: ['caderno.aba.circule', 'Circule o desenho'], titulo: ['caderno.titulo.circule', 'Circule o desenho'],
      instr: ['caderno.instr.circule', 'Leia a palavra em Enawenê-Nawê e toque no desenho certo.'],
      instrP: ['caderno.instrP.circule', 'Leia a palavra em Enawenê-Nawê e circule o desenho certo.'],
      gerar: () => C.amostra(D, 8).map(x => ({ x, ops: C.embaralha([x, ...C.amostra(D.filter(y => y !== x), 2)]) })),
      tela: (el, it) => { el.innerHTML += `<div class="grade-itens" style="grid-template-columns:repeat(auto-fill,minmax(300px,1fr))">${it.map(({ x, ops }, i) => `<div class="item-ativ"><span class="num">${i + 1}.</span><span class="palavra-grande" lang="unk">${esc(x.palavra)}</span>${pt(x)}<div class="opcoes-linha opcoes-fig">${ops.map(o => `<button type="button" aria-label="desenho" ${o === x ? 'data-certa="1"' : ''}><img src="${img(o)}" alt=""></button>`).join('')}</div></div>`).join('')}</div><p class="retorno" data-retorno></p>`; opcoesTela(el); },
      folha: (it, g) => `<div class="g2" style="gap:8mm 8mm;margin-top:4mm">${it.map(({ x, ops }, i) => `<div class="cel"><span class="n">${i + 1}.</span> <span class="palavra-p">${esc(x.palavra)}</span><div class="figs-p">${ops.map(o => `<img class="${g && o === x ? 'certa' : ''}" src="${img(o, 1)}" alt="">`).join('')}</div></div>`).join('')}</div>` },

    { id: 'ligue', aba: ['caderno.aba.ligue', 'Ligue'], titulo: ['caderno.titulo.ligue', 'Ligue a palavra ao desenho'],
      instr: ['caderno.instr.ligue', 'Toque numa palavra em Enawenê-Nawê e depois no desenho dela.'],
      instrP: ['caderno.instrP.ligue', 'Ligue cada palavra em Enawenê-Nawê ao desenho dela.'],
      gerar: () => { const e = C.amostra(D, 6); return { e, d: C.embaralha(e) }; },
      tela: (el, it) => {
        el.innerHTML += `<div class="ligue"><svg aria-hidden="true"></svg>${it.e.map((x, i) => `<button type="button" class="esq" lang="unk" data-p="${esc(x.palavra)}">${esc(x.palavra)}</button><button type="button" class="dir dir-fig" data-p="${esc(it.d[i].palavra)}" aria-label="desenho"><img src="${img(it.d[i])}" alt=""></button>`).join('')}</div><p class="retorno" data-retorno></p>`;
        const box = $('.ligue', el), svg = $('svg', box); let esc1 = null; const feitos = [];
        const desenha = () => { const r = box.getBoundingClientRect(); svg.innerHTML = feitos.map(([a, b]) => { const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect(); return `<line x1="${ra.right - r.left}" y1="${ra.top + ra.height / 2 - r.top}" x2="${rb.left - r.left}" y2="${rb.top + rb.height / 2 - r.top}" stroke="#2F7D4F" stroke-width="4" stroke-linecap="round"/>`; }).join(''); };
        window.addEventListener('resize', desenha);
        box.addEventListener('click', ev => {
          const b = ev.target.closest('button'); if (!b || b.classList.contains('feito')) return;
          if (b.classList.contains('esq')) { $$('.esq', box).forEach(x => x.classList.remove('escolhido')); b.classList.add('escolhido'); esc1 = b; return; }
          if (!esc1) return;
          if (esc1.dataset.p === b.dataset.p) { esc1.classList.replace('escolhido', 'feito'); b.classList.add('feito'); feitos.push([esc1, b]); esc1 = null; desenha(); }
          else { b.animate([{ transform: 'translateX(-6px)' }, { transform: 'translateX(6px)' }, { transform: 'none' }], 250); }
          placar($('[data-retorno]', el), feitos.length, it.e.length);
        });
      },
      folha: (it, g) => `<div class="lig lig-fig">${it.e.map((x, i) => `<span class="a">${esc(x.palavra)}${g ? ` <span class="resp">(${String.fromCharCode(65 + it.d.indexOf(x))})</span>` : ''}</span><span></span><span class="b"><b>${String.fromCharCode(65 + i)}</b><img src="${img(it.d[i], 1)}" alt=""></span>`).join('')}</div>` },

    { id: 'enumere', aba: ['caderno.aba.enumere', 'Enumere'], titulo: ['caderno.titulo.enumere', 'Enumere'],
      instr: ['caderno.instr.enumere', 'Escreva no quadrinho de cada desenho o número da palavra em Enawenê-Nawê.'],
      instrP: ['caderno.instrP.enumere', 'Escreva no quadrinho de cada desenho o número da palavra em Enawenê-Nawê.'],
      gerar: () => { const e = C.amostra(D, 8); return { e, d: C.embaralha(e) }; },
      tela: (el, it) => { el.innerHTML += `<div class="grade-itens" style="grid-template-columns:minmax(160px,1fr) 2fr"><ol style="font:800 22px/2 Georgia,serif;margin:0" lang="unk">${it.e.map(x => `<li>${esc(x.palavra)}</li>`).join('')}</ol><div class="enumere-figs">${it.d.map(x => `<label><input class="num-caixa" inputmode="numeric" data-resp="${it.e.indexOf(x) + 1}" aria-label="número"><img class="fig" src="${img(x)}" alt="">${pt(x)}</label>`).join('')}</div></div>` + conferirBtn; },
      folha: (it, g) => `<div class="lista-num"><div>${it.e.map((x, i) => `<p class="palavra-p" style="margin:0 0 9mm">${i + 1}. ${esc(x.palavra)}</p>`).join('')}</div><div class="g2" style="gap:4mm">${it.d.map(x => `<div class="cel" style="display:flex;gap:3mm;align-items:center"><span class="q">${g ? it.e.indexOf(x) + 1 : ''}</span><img src="${img(x, 1)}" alt="" style="height:24mm;width:30mm;object-fit:contain"></div>`).join('')}</div></div>` },

    { id: 'complete', aba: ['caderno.aba.complete', 'Complete as letras'], titulo: ['caderno.titulo.complete', 'Complete com as vogais'],
      instr: ['caderno.instr.complete', 'Escreva as vogais que faltam: a e i o.'],
      instrP: ['caderno.instrP.complete', 'Pinte o desenho e complete o nome com as vogais que faltam: a e i o.'],
      gerar: () => C.amostra(D.filter(x => x.palavra.length <= 8), 8),
      tela: (el, it) => { el.innerHTML += `<div class="grade-itens">${it.map((x, i) => `<div class="item-ativ"><span class="num">${i + 1}.</span><img class="fig" src="${img(x)}" alt=""><div class="letras-palavra" lang="unk">${[...x.palavra].map(l => C.vogal(l) ? `<input class="letra-falta" maxlength="1" data-resp="${l}" aria-label="vogal" autocomplete="off" autocapitalize="off">` : `<span>${l}</span>`).join('')}</div>${pt(x)}</div>`).join('')}</div>` + conferirBtn;
        el.addEventListener('input', e => { if (e.target.classList.contains('letra-falta') && e.target.value) { const t = $$('input.letra-falta', el), k = t.indexOf(e.target); if (t[k + 1]) t[k + 1].focus(); } }); },
      folha: (it, g) => `<div class="g4">${it.map((x, i) => `<div class="cel"><span class="n">${i + 1}.</span><img src="${img(x, 1)}" alt=""><p class="lacunas" style="margin:2mm 0 0">${[...x.palavra].map(l => C.vogal(l) ? (g ? `<span class="resp">${l}</span>` : '_') : l).join('')}</p></div>`).join('')}</div>` },

    { id: 'conte', aba: ['caderno.aba.conte', 'Conte as letras'], titulo: ['caderno.titulo.conte', 'Conte as letras'],
      instr: ['caderno.instr.conte', 'Para cada palavra, escreva a primeira letra, a última letra e conte as vogais, as consoantes e todas as letras.'],
      instrP: ['caderno.instrP.conte', 'Para cada palavra, escreva a primeira letra, a última letra e conte as vogais, as consoantes e todas as letras.'],
      gerar: () => C.amostra(D, 8),
      cols: [['caderno.col.primeira', 'Primeira letra'], ['caderno.col.ultima', 'Última letra'], ['caderno.col.vogais', 'Vogais'], ['caderno.col.consoantes', 'Consoantes'], ['caderno.col.todas', 'Todas as letras']],
      sim: ['A…', '…A', 'a e i o', 'd h k…', '1 2 3'],
      resp: x => [x.palavra[0], x.palavra.at(-1), vogais(x.palavra), [...x.palavra].length - vogais(x.palavra), [...x.palavra].length],
      cab() { return `<tr><th aria-label="Palavra">✎</th>${this.cols.map((c, k) => `<th><span class="simbolo">${this.sim[k]}</span><br>${T(c[0], c[1])}</th>`).join('')}</tr>`; },
      tela(el, it) { el.innerHTML += `<div style="overflow-x:auto"><table class="conte">${this.cab()}${it.map(x => `<tr><td lang="unk">${esc(x.palavra)}</td>${this.resp(x).map((r, k) => `<td><input data-resp="${r}" ${k > 1 ? 'inputmode="numeric"' : 'maxlength="1"'} aria-label="${this.cols[k][1]} de ${esc(x.palavra)}" autocomplete="off" autocapitalize="off"></td>`).join('')}</tr>`).join('')}</table></div>` + conferirBtn; },
      folha(it, g) { return `<table class="conte-p">${this.cab()}${it.map(x => `<tr><td>${esc(x.palavra)}</td>${this.resp(x).map(r => `<td class="r">${g ? r : ''}</td>`).join('')}</tr>`).join('')}</table><p style="font-size:13pt;margin-top:5mm">a e i o · ã ẽ ĩ õ &nbsp;|&nbsp; d h k l m n ñ r s t w x y</p>`; } },

    { id: 'ditado', aba: ['caderno.aba.ditado', 'Ditado'], titulo: ['caderno.titulo.ditado', 'Ditado'],
      instr: ['caderno.instr.ditado', 'A professora ou o professor diz a palavra em Enawenê-Nawê. Escreva a palavra.'],
      instrP: ['caderno.instrP.ditado', 'A professora ou o professor diz a palavra em Enawenê-Nawê. Escreva a palavra na linha.'],
      gerar: () => C.amostra(D, 8),
      tela: (el, it) => { el.innerHTML += `<p class="so-professor ditado-prof">👩‍🏫 ${it.map((x, i) => `<b>${i + 1}.</b> <span lang="unk">${esc(x.palavra)}</span> <span class="pt-professor">(${esc(x.pt)})</span>`).join(' · ')}</p><div style="display:grid;gap:12px;max-width:560px">${it.map((x, i) => `<label style="display:grid;grid-template-columns:40px 1fr;gap:12px;align-items:end;font:900 20px inherit">${i + 1}.<input class="escreve" lang="unk" data-resp="${esc(x.palavra)}" aria-label="palavra ${i + 1}" autocomplete="off" autocapitalize="off" spellcheck="false"></label>`).join('')}</div>` + conferirBtn; },
      folha: (it, g) => `<div style="display:grid;grid-template-columns:12mm 1fr;gap:9mm 4mm;font-size:15pt;align-items:end;margin-top:6mm">${it.map((x, i) => `<span>${i + 1}.</span><div class="linha-p">${g ? `<span class="resp">${esc(x.palavra)}</span>` : ''}</div>`).join('')}</div>` },

    { id: 'desenhe', aba: ['caderno.aba.desenhe', 'Para desenhar'], titulo: ['caderno.titulo.desenhe', 'Para desenhar'],
      instr: ['caderno.instr.desenhe', 'Leia a palavra em Enawenê-Nawê e desenhe no quadro.'],
      instrP: ['caderno.instrP.desenhe', 'Leia a palavra em Enawenê-Nawê e desenhe no quadro.'],
      gerar: () => C.amostra(D, 6), semGabarito: true,
      tela: (el, it) => { el.innerHTML += `<div class="grade-itens" style="grid-template-columns:repeat(auto-fill,minmax(260px,1fr))">${it.map(x => `<div class="item-ativ"><div class="quadro-desenho" style="aspect-ratio:4/3"><canvas></canvas></div><span class="palavra-grande" lang="unk">${esc(x.palavra)}</span>${pt(x)}<button class="btn" type="button" data-apaga aria-label="Apagar">✕</button></div>`).join('')}</div>`;
        $$('.item-ativ', el).forEach(c => { const q = C.quadro($('canvas', c), { cor: '#111827', largura: 5 }); $('[data-apaga]', c).onclick = () => q.limpa(); }); },
      folha: it => `<div class="g2" style="gap:6mm 8mm">${it.map(x => `<div class="cel"><div class="caixa-p" style="height:62mm"></div><p class="palavra-p" style="margin:2mm 0 0">${esc(x.palavra)}</p></div>`).join('')}</div>` },
  ];

  const estado = {};
  let atual = EX[0];
  const abas = $('#abas');
  abas.innerHTML = EX.map((x, i) => `<button type="button" role="tab" data-id="${x.id}"><b>${i + 1}</b> ${T(x.aba[0], x.aba[1])}</button>`).join('');
  abas.addEventListener('click', e => { const b = e.target.closest('button'); if (b) mostra(EX.find(x => x.id === b.dataset.id)); });
  $('#nova').onclick = () => { estado[atual.id] = atual.gerar(); mostra(atual); };
  $('#imprimir').onclick = () => {
    const it = estado[atual.id], g = $('#gab').checked && !atual.semGabarito;
    const tit = T(atual.titulo[0], atual.titulo[1]), ins = T(atual.instrP[0], atual.instrP[1]);
    const folhas = [C.folha(tit, ins, atual.folha(it, false))];
    if (g) folhas.push(C.folha(tit + ' · ✓', ins, atual.folha(it, true)));
    C.imprimir(folhas);
  };
  function mostra(ex) {
    atual = ex; estado[ex.id] = estado[ex.id] || ex.gerar();
    $$('button', abas).forEach(b => b.setAttribute('aria-pressed', b.dataset.id === ex.id));
    const el = $('#ativ'); const novo = el.cloneNode(false); el.replaceWith(novo);
    novo.innerHTML = `<p class="olho">${EX.indexOf(ex) + 1} / ${EX.length}</p><h2>${T(ex.titulo[0], ex.titulo[1])}</h2><p class="instr">${T(ex.instr[0], ex.instr[1])}</p>`;
    ex.tela(novo, estado[ex.id]);
    novo.addEventListener('click', e => { if (e.target.closest('[data-conferir]')) conferirInputs(novo); });
    $('#gab').closest('label').hidden = !!ex.semGabarito;
    try { history.replaceState(null, '', '#' + ex.id); } catch (e) { }
  }
  mostra(EX.find(x => '#' + x.id === location.hash) || EX[0]);
})();
