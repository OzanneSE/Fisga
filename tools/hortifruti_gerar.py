# Gera hortifruti.html (pedido editável de hortifrúti, exporta .xlsx sem internet)
# Lista de partida: compras da semana pela base de 08/12 (165 carta + 39 executivo, folga 15%)
# Uso: python3 tools/hortifruti_gerar.py /caminho/lista.json
import json,sys
VERSAO='v1 · 08/12'
d=json.load(open(sys.argv[1]))
h=open('tools/hortifruti_modelo.html',encoding='utf-8').read()
h=h.replace('__VERSAO__',VERSAO).replace('__DADOS__',json.dumps(d,ensure_ascii=False))
open('hortifruti.html','w',encoding='utf-8').write(h);print(len(d),'itens')
