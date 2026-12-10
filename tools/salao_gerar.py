#!/usr/bin/env python3
"""Gera, da fonte única tools/salao_dados.py:
- admin/treino/pacote_fisga.json  (pacote npl-manual do app de treino)
- admin/salao.html                (cardápio expandido, glossário, serviço e briefings para leitura e aprovação)
Uso: python3 tools/salao_gerar.py            -> rascunho
     python3 tools/salao_gerar.py --aprovar "Guilherme Mora" -> versão aprovada (gera nova versão)
"""
import hashlib, json, sys, html, datetime, os
sys.path.insert(0, os.path.dirname(__file__))
import salao_dados as D
import vinhos_dados as V

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
aprovador = None
liberado = '--liberar' in sys.argv
if '--aprovar' in sys.argv:
    aprovador = sys.argv[sys.argv.index('--aprovar') + 1]
elif liberado:
    aprovador = 'Fran Ozanne · liberado para a abertura, revisão do Guilherme pendente'

fonte = os.path.join(RAIZ, 'cardapio.html')
sha = hashlib.sha256(open(fonte, 'rb').read()).hexdigest()

def texto_prato(p):
    _id, sec, nome, preco, desc, porc, alerg, pitch, infl, aten, vender = p
    linhas = [f"Em 15 s: {pitch}", f"Na carta: {desc}", f"Preço: {preco}", f"Porção: {porc}",
              f"Alérgenos: {alerg}", f"Influência: {infl}"]
    if aten: linhas.append(f"Atenção: {aten}")
    if vender: linhas.append(f"Para vender: {vender}")
    vv = V.linha_vinho(_id)
    linhas.append(f"Vinho: {vv}" if vv else "Vinho: harmonização pendente.")
    return "\n".join(linhas)

items = [{"id": p[0], "name": p[2], "service": "Carta", "category": p[1],
          "description": texto_prato(p), "reference": f"Cardápio do site (V2, 09/12) › {p[1]} › {p[2]}"} for p in D.PRATOS]
items += [{"id": e[0], "name": e[1], "service": "Executivo", "category": "Almoço executivo",
           "description": e[2], "reference": "Cardápio do site (V2, 09/12) › Almoço executivo"} for e in D.EXECUTIVO]
gl = "\n".join(f"{t}: {x}" for t, x in D.GLOSSARIO)
items.append({"id": "glossario", "name": "Glossário da casa", "service": "Consulta", "category": "Glossário",
              "description": gl, "reference": "Glossário do salão (versão de 09/12)"})
protocols = [{"id": p[0], "name": p[1], "description": f"{p[2]}\nSituação: {p[3]}.",
              "reference": "Guia do garçom do Fisga (versão de 09/12)"} for p in D.PROTOCOLOS]

ok = aprovador is not None
questions = []
for q in D.PERGUNTAS:
    qid, comp, prompt, opts, ci, expl, its, prs = q
    d = {"id": qid, "competence": comp, "prompt": prompt, "options": opts, "correct_index": ci,
         "explanation": expl, "source_item_ids": its, "status": "approved" if ok else "draft", "active": ok}
    if prs: d["source_protocol_ids"] = prs
    questions.append(d)

agora = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')
versao = D.VERSAO + ("-aprovado" if ok else "-rascunho")
review = {"status": "approved", "by": aprovador, "at": agora} if ok else {"status": "draft"}
pacote = {"format": "npl-manual", "schema_version": 1,
          "restaurant": {"id": "fisga", "name": "Fisga · Peixe, brasa e vinho"},
          "version": versao, "review": review,
          "source": {"file_name": "cardapio.html", "sha256": sha},
          "notes": ["Cardápio celular V2 de 09/12/2026, igual ao publicado no site.",
                    "Liberado pelo Fran para a equipe treinar na abertura. Frases de 15 s, influências e dicas de venda seguem em revisão com o Guilherme." if liberado else "Descrições de 15 s, influências e dicas de venda são propostas para a revisão do Guilherme.",
                    "Alérgenos seguem o cardápio publicado. Falta conferir com o catálogo de etiquetas e com a nutricionista.",
                    "Vinho: " + V.STATUS],
          "items": items, "protocols": protocols, "questions": questions}
os.makedirs(os.path.join(RAIZ, 'admin', 'treino'), exist_ok=True)
json.dump(pacote, open(os.path.join(RAIZ, 'admin', 'treino', 'pacote_fisga.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- página de leitura
e = html.escape
secs = []
for p in D.PRATOS:
    if p[1] not in secs: secs.append(p[1])
def card(p):
    _id, sec, nome, preco, desc, porc, alerg, pitch, infl, aten, vender = p
    cru = ' <span class="tag cru">CRU</span>' if 'cru' in aten.lower() else ''
    out = f'<div class="item" id="{_id}"><div class="linha"><div class="nome">{e(nome)}{cru}</div><div class="preco">{e(preco)}</div></div>'
    out += f'<div class="pitch">“{e(pitch)}”</div><div class="desc">{e(desc)}</div>'
    out += f'<dl><dt>Porção</dt><dd>{e(porc)}</dd><dt>Alérgenos</dt><dd>{e(alerg)}</dd><dt>Influência</dt><dd>{e(infl)}</dd>'
    if aten: out += f'<dt>Atenção</dt><dd>{e(aten)}</dd>'
    if vender: out += f'<dt>Para vender</dt><dd>{e(vender)}</dd>'
    vv = V.linha_vinho(_id)
    out += (f'<dt>Vinho</dt><dd>{e(vv)}</dd></dl></div>' if vv else '<dt>Vinho</dt><dd class="pend">pendente</dd></dl></div>')
    return out
carta = ''.join(f'<section><h3>{e(s.upper())}</h3>' + ''.join(card(p) for p in D.PRATOS if p[1] == s) + '</section>' for s in secs)
carta += '<section><h3>ALMOÇO EXECUTIVO</h3>' + ''.join(f'<div class="item"><div class="nome">{e(n)}</div><div class="desc">{e(t)}</div></div>' for _, n, t in D.EXECUTIVO) + '</section>'
glos = '<section><h3>GLOSSÁRIO</h3><dl class="glos">' + ''.join(f'<dt>{e(t)}</dt><dd>{e(x)}</dd>' for t, x in D.GLOSSARIO) + '</dl></section>'
def prot(p, filtro):
    return ''.join(f'<div class="item"><div class="linha"><div class="nome">{e(x[1])}</div></div><div class="desc">{e(x[2])}</div><div class="meta">{e(x[3])}</div></div>' for x in p if filtro(x))
serv = '<section><h3>GUIA DO GARÇOM</h3>' + prot(D.PROTOCOLOS, lambda x: not x[0].startswith('p-briefing')) + '</section>'
brief = '<section><h3>BRIEFINGS</h3>' + prot(D.PROTOCOLOS, lambda x: x[0].startswith('p-briefing')) + '</section>'
def perg(q):
    qid, comp, prompt, opts, ci, expl, its, prs = q
    li = ''.join(f'<li{" class=ok" if i == ci else ""}>{e(o)}</li>' for i, o in enumerate(opts))
    return f'<details class="item"><summary><b>{qid[1:]}.</b> {e(prompt)} <span class="tag">{comp}</span></summary><ol type="A">{li}</ol><div class="desc">{e(expl)}</div></details>'
pergs = f'<section><h3>PERGUNTAS DO TREINO · {len(D.PERGUNTAS)}</h3>' + ''.join(perg(q) for q in D.PERGUNTAS) + '</section>'
estado = 'LIBERADO PARA TREINO · REVISÃO DO GUILHERME PENDENTE' if liberado else f'APROVADO por {e(aprovador)}' if ok else 'RASCUNHO para aprovação do Guilherme'

pagina = f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><meta name="theme-color" content="#E9E3D8">
<title>Fisga · Salão</title><link rel="stylesheet" href="../fisga.css">
<style>
.abas{{position:sticky;top:0;z-index:5;background:var(--fundo);display:flex;gap:6px;overflow-x:auto;padding:10px 0;border-bottom:2px solid var(--fogo);margin:0 -22px 30px;padding-left:22px}}
.abas button{{font:600 12px var(--sans);letter-spacing:.12em;text-transform:uppercase;border:1px solid var(--regua);background:transparent;color:var(--tinta-2);padding:10px 12px;border-radius:2px;white-space:nowrap}}
.abas button.on{{background:var(--fogo);border-color:var(--fogo);color:#F2EDE4}}
.aba{{display:none}}.aba.on{{display:block}}
.pitch{{font-family:var(--serif);font-style:italic;font-size:17px;line-height:1.45;margin:6px 0 8px}}
dl{{display:grid;grid-template-columns:96px 1fr;gap:4px 10px;font-family:var(--sans);font-size:14px;margin-top:10px}}
dt{{color:var(--tinta-3);font-weight:600}}dd{{color:var(--tinta-2)}}.pend{{color:var(--fogo)}}
.glos{{grid-template-columns:130px 1fr}}
.tag{{font:600 10.5px var(--sans);letter-spacing:.1em;border:1px solid var(--regua);padding:1px 6px;border-radius:2px;color:var(--tinta-3);vertical-align:middle}}
.tag.cru{{border-color:var(--frio);color:var(--frio)}}
details summary{{font-family:var(--sans);font-size:15px;cursor:pointer;line-height:1.5}}
details ol{{font-family:var(--sans);font-size:14px;margin:8px 0 8px 22px;color:var(--tinta-2)}}li.ok{{color:var(--tinta);font-weight:600}}li.ok::after{{content:"  ✓ gabarito";color:var(--fogo)}}
.estado{{font:600 12px var(--sans);letter-spacing:.14em;text-align:center;color:var(--fogo);margin:-20px 0 26px}}
</style></head><body><div class="folha">
<p class="voltar" style="font-family:var(--sans);font-size:13px;letter-spacing:.12em;padding-top:18px"><a href="./">← ADMIN</a></p>
<header><div class="logotipo">FISGA</div><div class="descritor">SALÃO · VERSÃO {e(D.VERSAO)}</div></header>
<div class="estado">{estado}</div>
<p class="intro">Uma fonte só para o cardápio expandido, o guia do garçom, os briefings e o app de treino. As frases de 15 s, as influências e as dicas de venda são propostas para revisão.</p>
<div class="abas"><button class="on" data-a="carta">Cardápio</button><button data-a="glos">Glossário</button><button data-a="serv">Serviço</button><button data-a="brief">Briefings</button><button data-a="perg">Perguntas</button></div>
<div class="aba on" id="carta">{carta}</div><div class="aba" id="glos">{glos}</div><div class="aba" id="serv">{serv}</div>
<div class="aba" id="brief">{brief}</div><div class="aba" id="perg">{pergs}</div>
<footer><div class="assinatura">FISGA · SALÃO · GERADO EM {datetime.date.today().strftime("%d/%m/%Y")}</div></footer></div>
<script>document.querySelector('.abas').onclick=function(ev){{var b=ev.target.closest('button');if(!b)return;document.querySelectorAll('.abas button').forEach(function(x){{x.classList.toggle('on',x===b)}});document.querySelectorAll('.aba').forEach(function(a){{a.classList.toggle('on',a.id===b.dataset.a)}});scrollTo(0,0)}};</script>
</body></html>'''
open(os.path.join(RAIZ, 'admin', 'salao.html'), 'w', encoding='utf-8').write(pagina)
print(len(items), 'itens ·', len(protocols), 'protocolos ·', len(questions), 'perguntas ·', versao)
