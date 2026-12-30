#!/usr/bin/env python3
"""Coloca a pesquisa do Google nas tres janelas do Aluminio:
janela 1 = Web, janela 2 = Noticias, janela 3 = Imagens."""
import pathlib
p = pathlib.Path("index.html"); s = p.read_text(encoding="utf-8")
assert "busca-google" not in s

css = """
  .busca-google{display:flex;gap:8px;margin-top:14px;position:relative;z-index:1}
  .busca-google input{
    flex:1;min-width:0;border:1px solid rgba(90,100,115,.45);border-radius:999px;
    padding:14px 18px;font:inherit;font-size:1rem;color:#23272e;background:#fff;
    box-shadow:inset 0 2px 6px rgba(70,80,95,.25);outline:none}
  .busca-google input:focus{border-color:#4285f4;box-shadow:0 0 0 3px rgba(66,133,244,.3)}
  .busca-google button{flex:0 0 auto;border-radius:999px;padding:14px 20px}
  .g{font-weight:900}.g .b{color:#4285f4}.g .r{color:#ea4335}
  .g .y{color:#fbbc05}.g .v{color:#34a853}
"""
s = s.replace("</style>", css + "</style>", 1)

def busca(rotulo, tbm, dica):
    oculto = f'<input type="hidden" name="tbm" value="{tbm}">' if tbm else ""
    return f"""
    <form class="busca-google" action="https://www.google.com/search" method="get" target="_blank" rel="noopener">
      {oculto}
      <input type="search" name="q" placeholder="{dica}" aria-label="Pesquisar no Google {rotulo}" autocomplete="off" enterkeyhint="search">
      <button type="submit" aria-label="Buscar {rotulo}"><span class="g"><span class="b">G</span><span class="r">o</span><span class="y">o</span><span class="b">g</span><span class="v">l</span><span class="r">e</span></span></button>
    </form>"""

# janela 1: depois do subtitulo
alvo1 = '<p class="sub">Interface metálica · feita no Termux</p>'
assert alvo1 in s
s = s.replace(alvo1, alvo1 + busca("na web", "", "Pesquisar no Google"), 1)

# janela 2: depois dos chips de status
alvo2 = '<span class="chip" id="modo">navegador</span>\n    </div>'
assert alvo2 in s
s = s.replace(alvo2, alvo2 + busca("notícias", "nws", "Pesquisar notícias no Google"), 1)

# janela 3: antes dos botoes
alvo3 = '<div class="botoes">'
assert alvo3 in s
s = s.replace(alvo3, busca("imagens", "isch", "Pesquisar imagens no Google") + "\n    " + alvo3, 1)

p.write_text(s, encoding="utf-8")
print("BUSCAS_OK", s.count("busca-google"), len(s), "bytes")
