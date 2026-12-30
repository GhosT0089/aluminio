#!/usr/bin/env python3
"""Uma so busca, destaques cyberpunk, adicionar links com logo,
carrossel reflexivo inovador com animacoes proprias."""
import pathlib, re
p = pathlib.Path("index.html"); s = p.read_text(encoding="utf-8")

# 1) retira a pesquisa de imagens (fica so a de noticias)
s = re.sub(r'\s*<form class="busca-google" style="margin-top:0".*?</form>', "", s, flags=re.S)
assert s.count("busca-google") >= 1 and "imagens no Google" not in s

# 2) destaques: nomes/fontes/imagens cyberpunk
s = s.replace('"Brasil","📰","Principais notícias do Brasil agora"',
              '"BRASIL//AGORA","⬢","Feed principal do país em tempo real"')
s = s.replace('"Uberlândia","🏙️","O que está acontecendo em Uberlândia"',
              '"UDI//LOCAL","⬣","Sinais da cidade: Uberlândia agora"')
s = s.replace('"Economia","💰","Dólar, ouro e petróleo hoje"',
              '"OURO//ÓLEO","◆","Dólar, ouro e petróleo no radar"')
s = s.replace('"Esporte","⚽","Futebol: jogos e resultados"',
              '"ARENA//GG","⬟","Futebol e games: placar ao vivo"')
s = s.replace('"Tecnologia","🤖","Inteligência artificial e tecnologia"',
              '"IA//FUTURO","⬡","Inteligência artificial e tecnologia"')
s = s.replace('"Mundo","🌎","EUA, Rússia e China em destaque"',
              '"MUNDO//WAR","⬢","EUA, Rússia e China em destaque"')

css = """
  /* ===== carrossel reflexivo inovador ===== */
  .trilho{perspective:900px;padding-bottom:34px;
    -webkit-box-reflect:below -18px linear-gradient(transparent 62%,rgba(255,255,255,.28))}
  .cartao{transform-style:preserve-3d;will-change:transform;
    animation:entra .7s ease both,flutua 4.2s ease-in-out infinite}
  .cartao::after{content:"";position:absolute;top:-30%;bottom:-30%;width:34%;left:-45%;
    background:linear-gradient(100deg,transparent,rgba(255,255,255,.65),transparent);
    transform:skewX(-20deg);animation:varre 4.8s ease-in-out infinite}
  @keyframes flutua{0%,100%{translate:0 0}50%{translate:0 -5px}}
  @keyframes varre{0%,60%{left:-45%}90%,100%{left:120%}}
  .cartao:active{animation:cliqueNeon .45s ease}
  @keyframes cliqueNeon{0%{transform:scale(1)}35%{transform:scale(1.16) rotateY(14deg)}
    70%{transform:scale(.96) rotateY(-8deg)}100%{transform:scale(1.05)}}
  /* destaques cyberpunk */
  .destaque .foto{font-family:"Courier New",monospace;font-size:2.6rem;color:#00f6ff;
    text-shadow:0 0 14px #00f6ff,2px 2px 0 #ff00c8;
    background-image:repeating-linear-gradient(0deg,transparent 0 4px,rgba(0,255,255,.22) 4px 5px),
                     linear-gradient(140deg,#160a33,#05020f)!important}
  .destaque small{font-family:"Courier New",monospace;color:#ffe600;letter-spacing:.14em}
  .destaque b{font-family:"Courier New",monospace;color:#d8fbff}
  .destaque:active{animation:glitch .45s steps(2) both}
  @keyframes glitch{0%{transform:translate(0)}25%{transform:translate(-4px,2px) skewX(-4deg);
    filter:hue-rotate(90deg)}50%{transform:translate(4px,-2px) skewX(4deg)}
    75%{transform:translate(-2px,0);filter:hue-rotate(-60deg)}100%{transform:scale(1.03)}}
  /* adicionar link */
  #addLink{margin-top:2px;padding:10px 16px;border-radius:12px;font-size:.95rem}
  #formAdd{display:none;gap:8px;margin-top:10px;position:relative;z-index:2}
  #formAdd.on{display:grid}
  #formAdd input{border:1px solid rgba(0,255,255,.7);border-radius:12px;padding:12px 14px;
    font:inherit;background:#0a0618;color:#d8fbff;outline:none}
  #formAdd label{color:#9be9ff;font-weight:800;font-size:.9rem}
  .excluir{position:absolute;top:6px;right:6px;z-index:3;width:26px;height:26px;padding:0;
    border-radius:50%;background:rgba(0,0,0,.65);color:#ff5c8a;font-size:.85rem}
"""
s = s.replace("</style>", css + "</style>", 1)

# 3) botao + formulario de adicionar link com logo anexada
form = """
    <button id="addLink" type="button">＋ Adicionar link</button>
    <form id="formAdd">
      <input id="novoNome" placeholder="Nome do site" required>
      <input id="novoUrl" placeholder="Endereço (ex.: exemplo.com)" required inputmode="url">
      <input id="novaCat" placeholder="Categoria (ex.: Social)">
      <label>Logo do link (imagem anexada)
        <input id="novaLogo" type="file" accept="image/*">
      </label>
      <button type="submit">Salvar no carrossel</button>
    </form>
"""
alvo = '<div class="trilho" id="trilho"></div>'
assert alvo in s
s = s.replace(alvo, alvo + form, 1)

js = """
  /* links do usuario com logo anexada (salvos no aparelho) */
  var CHAVE='neonLinksUsuario';
  function linksUsuario(){ try{return JSON.parse(localStorage.getItem(CHAVE)||'[]')}catch(e){return[]} }
  function desenharUsuario(){
    document.querySelectorAll('.cartao.usuario').forEach(function(el){el.remove()});
    linksUsuario().forEach(function(l,i){
      var a=document.createElement('a');
      a.className='cartao usuario'; a.href=l.url; a.setAttribute('data-mini','1');
      a.style.background='linear-gradient(150deg,#3b0066,#00c8ff)';
      a.innerHTML='<img alt="Logo '+l.nome+'" src="'+l.logo+'"><b>'+l.nome+'</b><small>'+(l.cat||'Meu link')+'</small>'
        +'<button class="excluir" type="button" aria-label="Excluir">✕</button>';
      a.querySelector('.excluir').addEventListener('click',function(e){
        e.preventDefault(); e.stopPropagation();
        var lista=linksUsuario(); lista.splice(i,1);
        localStorage.setItem(CHAVE,JSON.stringify(lista)); desenharUsuario();
      });
      document.getElementById('trilho').appendChild(a);
    });
  }
  desenharUsuario();
  document.getElementById('addLink').addEventListener('click',function(){
    document.getElementById('formAdd').classList.toggle('on');
  });
  document.getElementById('formAdd').addEventListener('submit',function(e){
    e.preventDefault();
    var nome=document.getElementById('novoNome').value.trim();
    var url=document.getElementById('novoUrl').value.trim();
    var cat=document.getElementById('novaCat').value.trim();
    if(!/^https?:\\/\\//i.test(url)) url='https://'+url;
    var arquivo=document.getElementById('novaLogo').files[0];
    function salvar(logo){
      var lista=linksUsuario(); lista.push({nome:nome,url:url,cat:cat,logo:logo});
      localStorage.setItem(CHAVE,JSON.stringify(lista)); desenharUsuario();
      e.target.reset(); e.target.classList.remove('on');
      document.getElementById('trilho').scrollTo({left:99999,behavior:'smooth'});
    }
    if(arquivo){
      var leitor=new FileReader();
      leitor.onload=function(){ salvar(leitor.result); };
      leitor.readAsDataURL(arquivo);
    } else {
      var dominio=url.replace(/^https?:\\/\\//i,'').split('/')[0];
      salvar('https://www.google.com/s2/favicons?domain='+dominio+'&sz=128');
    }
  });
  /* carrossel anda sozinho e pausa no toque */
  (function(){
    var t=document.getElementById('trilho'), pausado=false;
    ['touchstart','pointerdown'].forEach(function(ev){
      t.addEventListener(ev,function(){pausado=true},{passive:true});});
    ['touchend','pointerup'].forEach(function(ev){
      t.addEventListener(ev,function(){setTimeout(function(){pausado=false},3500)},{passive:true});});
    setInterval(function(){
      if(pausado||document.hidden) return;
      t.scrollBy({left:116,behavior:'smooth'});
      if(t.scrollLeft+t.clientWidth>=t.scrollWidth-10)
        setTimeout(function(){t.scrollTo({left:0,behavior:'smooth'})},900);
    },3200);
  })();
"""
s = s.replace("  var mini=document.getElementById('mini')", js + "  var mini=document.getElementById('mini')", 1)
p.write_text(s, encoding="utf-8")
print("REFLEXO_OK", "addLink" in s, "BRASIL//AGORA" in s, len(s))
