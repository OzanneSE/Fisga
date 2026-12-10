#!/usr/bin/env python3
"""Gera admin/vinhos.html (Vinho e prato) da fonte única tools/vinhos_dados.py.
Uso: python3 tools/vinhos_gerar.py"""
import html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import vinhos_dados as V

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
FRIO = '<svg class="ic" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="18"/><circle cx="24" cy="24" r="13.5"/></svg>'
FOGO = '<svg class="ic" viewBox="0 0 48 48" aria-hidden="true"><path d="M24 43 C12.5 36.5 12.5 25 24 5 C35.5 25 35.5 36.5 24 43 Z"/><path d="M24 43 C18.5 39 18.5 31.5 24 21 C29.5 31.5 29.5 39 24 43"/></svg>'

def linha(k, v):
    return f'<div class="v"><span class="k">{k}</span><span>{e(v[0])} · {e(v[1])}</span></div>' if v else ''

corpo = []
for sec, cls, itens in V.HARMONIZACAO:
    corpo.append(f'<section class="{cls}"><div class="cab">{FRIO if cls == "frio" else FOGO}<div><h3>{e(sec)}</h3></div></div>')
    for _ids, nome, t, g, d, w in itens:
        corpo.append(f'<div class="item"><div class="nome">{e(nome)}</div>{linha("TAÇA", t)}{linha("GARRAFA", g)}{linha("DESTAQUE", d)}<div class="pq">{e(w)}</div></div>')
    corpo.append('</section>')
corpo.append('<section><div class="cab"><div><h3>REGRAS DA CASA</h3><div class="subtitulo">Decidido em 10/12</div></div></div>'
             + ''.join(f'<div class="item"><div class="nome s">{e(a)}</div><div class="desc">{e(b)}</div></div>' for a, b in V.REGRAS) + '</section>')

pagina = f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><meta name="theme-color" content="#E9E3D8">
<title>Fisga · Vinho e prato</title><link rel="stylesheet" href="../fisga.css">
<style>
.v{{display:flex;gap:12px;font-family:var(--sans);font-size:15.5px;line-height:1.45;margin-top:5px;color:var(--tinta)}}
.k{{flex:0 0 74px;font-weight:600;font-size:10.5px;letter-spacing:.16em;color:var(--tinta-3);padding-top:4px}}
section.frio .k{{color:var(--frio)}}section.fogo .k{{color:var(--fogo)}}
.pq{{font-style:italic;font-size:15.5px;line-height:1.45;color:var(--tinta-2);margin-top:7px}}
.nome.s{{font-size:18px}}.estado{{font:600 12px var(--sans);letter-spacing:.14em;text-align:center;color:var(--fogo);margin:-20px 0 26px}}
</style></head><body><button class="alternar" type="button" onclick="document.body.classList.toggle('escuro')">ESCURO</button><div class="folha">
<p style="font-family:var(--sans);font-size:13px;letter-spacing:.12em;padding-top:18px"><a href="./">← ADMIN</a></p>
<header><div class="logotipo">FISGA</div><div class="descritor">VINHO E PRATO</div></header>
<div class="estado">SUGESTÃO · VALIDAR COM O SOMMELIER</div>
<p class="intro">Cardápio de 09/12 com a carta de vinhos da casa. Para cada prato: uma taça, uma garrafa de entrada e uma de destaque. Preços em reais, da carta de vinhos.</p>
{"".join(corpo)}
<footer>{e(V.STATUS)} Safras mudam: confirmar na prova.<div class="assinatura">FISGA · VINHO E PRATO · {e(V.DATA)}</div></footer></div></body></html>'''
open(os.path.join(RAIZ, 'admin', 'vinhos.html'), 'w', encoding='utf-8').write(pagina)
print('admin/vinhos.html', len(pagina))
