# Gera as páginas de pedido editáveis (exportam .xlsx sem internet) a partir de tools/pedido_modelo.html
# Uso: python3 tools/pedidos_gerar.py
import json
M=open('tools/pedido_modelo.html',encoding='utf-8').read()
BASE='semana de 165 pessoas na carta e 39 no executivo, com 15% de folga, calculada pelo site de compras'
P=[
 dict(arq='hortifruti.html',dados='tools/hortifruti_partida_0812.json',TITULO='Pedido de hortifrúti',VERSAO='v1 · 08/12',KEY='fisga_horti_v1',ARQ='Fisga_hortifruti',ABA='Hortifruti',
      ENTREGA_EX='ex.: quarta, até 9h',OBSG_EX='ex.: ervas e folhas em entrega separada',NOTA='Lista de partida: '+BASE+' em 08/12.'),
 dict(arq='laticinios.html',dados='tools/laticinios_partida_0912.json',TITULO='Pedido de laticínios e ovos',VERSAO='v1 · 09/12',KEY='fisga_laticinios_v1',ARQ='Fisga_laticinios',ABA='Laticinios',
      ENTREGA_EX='ex.: terça, até 10h',OBSG_EX='ex.: manteiga sem sal, ovos brancos',NOTA='Lista de partida para 1 semana: '+BASE+' em 09/12. Bases do livro ainda sem quantidade (fonduta, por exemplo) não entram na conta.'),
 dict(arq='seco.html',dados='tools/seco_partida_0912.json',TITULO='Pedido de estoque seco',VERSAO='v1 · 09/12',KEY='fisga_seco_v1',ARQ='Fisga_seco',ABA='Seco',
      ENTREGA_EX='ex.: terça, quinzenal',OBSG_EX='ex.: azeite em lata de 5 l',NOTA='Lista de partida para 1 quinzena (2 semanas): '+BASE+' em 09/12. Itens de poucos gramas: comprar a menor embalagem. Bases do livro ainda sem quantidade não entram na conta.'),
]
for p in P:
    h=M
    for k,v in p.items():
        if k.isupper(): h=h.replace('__'+k+'__',v)
    d=json.load(open(p['dados'],encoding='utf-8'))
    h=h.replace('__DADOS__',json.dumps(d,ensure_ascii=False))
    assert '__' not in h.replace('__proto__',''), [x for x in h.split() if '__' in x][:3]
    open(p['arq'],'w',encoding='utf-8').write(h);print(p['arq'],len(d),'itens')
