#!/usr/bin/env python3
"""Estilo cyberpunk, sem nome visivel, links em janela menor interna."""
import pathlib, re
p = pathlib.Path("index.html"); s = p.read_text(encoding="utf-8")

# nome apenas interno: some da tela
s = s.replace("<h1>Alumínio</h1>", "<h1>NEON<span>//</span>LINKS</h1>")
s = s.replace("Instale o Alumínio como aplicativo", "Instale como aplicativo")
s = s.replace('content="#c9ced6"', 'content="#07030f"')

css = """
  /* ===== CYBERPUNK ===== */
  body{background:#07030f;color:#d8fbff}
  body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:50;opacity:.16;
    background:repeating-linear-gradient(0deg,transparent 0 3px,rgba(0,255,255,.5) 3px 4px)}
  .placa{background:linear-gradient(150deg,rgba(20,8,42,.96),rgba(4,18,34,.96));
    border:1px solid rgba(0,255,255,.65);border-radius:14px;
    box-shadow:0 0 0 1px rgba(255,0,200,.25),0 0 22px rgba(0,255,255,.35),
               inset 0 0 28px rgba(255,0,200,.14)}
  .placa::before{background:repeating-linear-gradient(90deg,rgba(0,255,255,.07) 0 2px,transparent 2px 6px);opacity:1}
  h1{color:#00f6ff;text-shadow:0 0 8px #00f6ff,2px 2px 0 #ff00c8;letter-spacing:.18em}
  h1 span{color:#ff00c8;text-shadow:0 0 10px #ff00c8}
  h2,.cat{color:#ffe600;text-shadow:0 0 8px rgba(255,230,0,.8)}
  .sub,.data,.dica{color:#9be9ff}
  .relogio{color:#00f6ff;text-shadow:0 0 12px #00f6ff,2px 2px 0 #ff00c8}
  .cartao{border:1px solid rgba(0,255,255,.7);border-radius:10px;
    box-shadow:0 0 16px rgba(0,255,255,.35),0 12px 24px rgba(0,0,0,.6)}
  .cartao:active,.cartao:hover{box-shadow:0 0 26px rgba(255,0,200,.75),0 18px 34px rgba(0,0,0,.7)}
  .destaque{background:#0d0620;color:#d8fbff;border:1px solid rgba(255,0,200,.55);border-radius:10px;
    box-shadow:0 0 14px rgba(255,0,200,.3)}
  .destaque small{color:#ffe600}
  .busca-google input{background:#0a0618;color:#d8fbff;border-color:rgba(0,255,255,.7);
    box-shadow:inset 0 0 14px rgba(0,255,255,.25)}
  .busca-google input::placeholder{color:#7fb7c9}
  button{background:linear-gradient(180deg,#1b0b38,#0a0618);color:#00f6ff;
    border:1px solid rgba(0,255,255,.7);box-shadow:0 0 14px rgba(0,255,255,.35)}
  #instalar{background:linear-gradient(90deg,#ff00c8,#6d00ff,#00c8ff);color:#fff;
    border:1px solid #ffe600;box-shadow:0 0 24px rgba(255,0,200,.65)}
  /* janela menor interna */
  #mini{position:fixed;inset:0;z-index:80;display:none;place-items:center;
    background:rgba(3,0,12,.72);backdrop-filter:blur(3px)}
  #mini.on{display:grid}
  .mini-janela{width:min(94vw,520px);height:min(80dvh,760px);display:flex;flex-direction:column;
    border-radius:16px;overflow:hidden;background:#0a0618;
    border:2px solid #00f6ff;box-shadow:0 0 34px rgba(0,255,255,.7),0 0 60px rgba(255,0,200,.45);
    animation:miniEntra .35s ease both}
  @keyframes miniEntra{from{opacity:0;transform:scale(.86) translateY(30px)}to{opacity:1;transform:none}}
  .mini-topo{display:flex;align-items:center;gap:8px;padding:10px 12px;
    background:linear-gradient(90deg,#1b0b38,#3b0066);color:#00f6ff;font-weight:900}
  .mini-topo b{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .mini-topo button{padding:8px 12px;border-radius:10px;font-size:.85rem}
  #miniFrame{flex:1;width:100%;border:0;background:#fff}
  .mini-aviso{padding:8px 12px;color:#9be9ff;font-size:.85rem;background:#0d0620}
"""
s = s.replace("</style>", css + "</style>", 1)

mini = """
<div id="mini" role="dialog" aria-label="Janela menor">
  <div class="mini-janela">
    <div class="mini-topo">
      <b id="miniTitulo">Janela</b>
      <button id="miniFora" type="button">Abrir fora ↗</button>
      <button id="miniFechar" type="button">✕</button>
    </div>
    <iframe id="miniFrame" name="miniFrame" title="Conteúdo do link"></iframe>
    <div class="mini-aviso">Se o site bloquear a janela menor, toque em “Abrir fora”.</div>
  </div>
</div>
"""
s = s.replace("</main>", "</main>\n" + mini, 1)

# links e destaques abrem na janela menor; buscas tambem
s = s.replace('target="_blank" rel="noopener"', 'data-mini="1"')
js = """
  var mini=document.getElementById('mini'), frame=document.getElementById('miniFrame'),
      titulo=document.getElementById('miniTitulo'), urlAtual='';
  function abrirMini(url,nome){
    urlAtual=url; titulo.textContent=nome||url; frame.src=url;
    mini.classList.add('on'); if(navigator.vibrate)navigator.vibrate(20);
  }
  document.addEventListener('click',function(e){
    var a=e.target.closest('a[data-mini]');
    if(!a) return;
    e.preventDefault();
    var nome=(a.querySelector('b')||{}).textContent||a.textContent.trim();
    abrirMini(a.href,nome);
  });
  document.querySelectorAll('form.busca-google').forEach(function(f){
    f.target='miniFrame';
    f.addEventListener('submit',function(){
      var q=f.querySelector('input[name=q]').value;
      urlAtual='https://www.google.com/search?q='+encodeURIComponent(q);
      titulo.textContent='Google: '+q; mini.classList.add('on');
    });
  });
  document.getElementById('miniFechar').addEventListener('click',function(){
    mini.classList.remove('on'); frame.src='about:blank';
  });
  document.getElementById('miniFora').addEventListener('click',function(){
    if(urlAtual) window.open(urlAtual,'_blank','noopener');
  });
  mini.addEventListener('click',function(e){
    if(e.target===mini){ mini.classList.remove('on'); frame.src='about:blank'; }
  });
"""
s = s.replace("  if ('serviceWorker' in navigator)", js + "  if ('serviceWorker' in navigator)", 1)
p.write_text(s, encoding="utf-8")
print("CYBERPUNK_OK", "NEON" in s, "miniFrame" in s, len(s))
