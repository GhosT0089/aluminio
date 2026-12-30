#!/usr/bin/env python3
"""Janela menor com versoes incorporaveis oficiais (embed) dos sites
que permitem, e cartao de previa para os que bloqueiam incorporacao."""
import pathlib
p = pathlib.Path("index.html"); s = p.read_text(encoding="utf-8")

velho = """  function abrirMini(url,nome){
    urlAtual=url; titulo.textContent=nome||url; frame.src=url;
    mini.classList.add('on'); if(navigator.vibrate)navigator.vibrate(20);
  }"""
novo = """  var EMBEDS = {
    'open.spotify.com': 'https://open.spotify.com/embed/playlist/37i9dQZF1DXcBWIGoYBM5M',
    'www.youtube.com': 'https://www.youtube.com/embed?listType=search&list=m%C3%BAsica',
    'youtube.com': 'https://www.youtube.com/embed?listType=search&list=m%C3%BAsica',
    'www.twitch.tv': 'https://player.twitch.tv/?channel=twitch&parent=ghost0089.github.io',
    'twitch.tv': 'https://player.twitch.tv/?channel=twitch&parent=ghost0089.github.io'
  };
  function abrirMini(url,nome){
    urlAtual=url; titulo.textContent=nome||url;
    var dominio=''; try{ dominio=new URL(url).hostname; }catch(e){}
    if (EMBEDS[dominio]) {
      frame.removeAttribute('srcdoc'); frame.src=EMBEDS[dominio];
    } else {
      frame.removeAttribute('src');
      frame.srcdoc = '<body style="margin:0;font-family:system-ui;background:#0a0618;color:#d8fbff;'
        + 'display:grid;place-items:center;min-height:100vh;text-align:center;padding:24px">'
        + '<div><div style="font-size:3rem">⬢</div>'
        + '<h2 style="color:#00f6ff">'+(nome||dominio)+'</h2>'
        + '<p>Este site não permite ser mostrado dentro de outra página.</p>'
        + '<p>Toque em <b>Abrir fora ↗</b> no topo da janela para abrir direto nele.</p></div></body>';
    }
    mini.classList.add('on'); if(navigator.vibrate)navigator.vibrate(20);
  }"""
assert velho in s
s = s.replace(velho, novo, 1)
s = s.replace('Se o site bloquear a janela menor, toque em “Abrir fora”.',
              'Spotify, YouTube e Twitch abrem aqui dentro pela versão oficial incorporável.')
p.write_text(s, encoding="utf-8")
print("EMBEDS_OK", "EMBEDS" in s, len(s))
