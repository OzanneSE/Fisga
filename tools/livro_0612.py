# Atualização do livro de receitas · 06/12/2026 · crocantes (telha, pele estufada, crocantes do mar)
import json,re
P='livro_receitas.json';J=json.load(open(P));F=J['fichas'];D={f['id']:f for f in F}
def it(i,q='',u='',o=''): return {"q":q,"u":u,"i":i,"o":o}
NOTA_PROP="Proporção 1 : 1,5 (proteína cozida : polvilho) é proposta do assistente pela técnica geral de krupuk, sem teste no Fisga. Entrada na carta decidida pelo Fran em 06/12."
# G25 · telha
g=D['G25'];g.update({"nome":"Telha de peixe (colar de salmão)","rev":"ajustada",
 "uso":"Telha de finalização (decidido pelo Fran, 06/12). Não é a pele crocante da carta.",
 "fonte":"Receita do Fran, 27/11 e teste de 06/12: colar no combinado a 120 °C, polvilho azedo, desidratar a cerca de 110 °C, pó roxo. Colar de salmão é descarte, custo zero hoje.",
 "passos":["Colar de salmão no combinado a 120 °C. Separar à mão a carne, a gordura e a pele clara das espinhas. Serve para outras aparas.",
  "Refogar cebola, alho e talo de cebolinha. Juntar o fumet e reduzir.",
  "Thermomix a 100 °C com o salmão até liso e quente.",
  "Juntar o polvilho azedo e o óleo. Bater 2 min aquecido, para gelatinizar o amido.",
  "Espatular fino no Silpat (ou estêncil de 1,5 mm). Desidratar a cerca de 110 °C até bem crocante.",
  "Quebrar no tamanho do prato. Pó roxo na saída."],
 "ponto":"Plana, fina, crocante, quebra seca.",
 "atencao":"Seca por completo: não estufa. Para estufar, ver a pele crocante (G56). Umidade amolece: pote seco com sílica de alimento.",
 "notas":""})
g['grupos'][1]={"t":"Finalização","itens":[it("Pó roxo (G04)","","q.b.")]}
g['lote'].update({"giro":"Sob demanda, com o colar do descarte","freq":"Sob demanda"})
base=dict(cat="Crocantes e fritos",praca="Guarnições",origem="prop",rev="base",val="Folha seca: a definir com o RT · pote hermético com sílica",fonte=NOTA_PROP)
lote=lambda anc,rq,porc,giro:{"anc":anc,"rq":rq,"ru":"g","rp":"≈","rt":"≈ "+str(rq/1000).replace('.',',')+" kg de massa crua","porc":porc,"giro":giro,"cob":"Folha seca: validade com o RT","freq":"1× por semana (rodada A)","guarda":"Folha seca crua em pote hermético com sílica, etiqueta com data. Estufar só na hora.","fator":1}
proc=lambda cozinhar,extra:["Bater a proteína cozida com o líquido "+cozinhar+" até liso.",
 "Juntar o polvilho doce e o sal (e o hondashi, se a receita levar). Cozinhar a 100 °C batendo, até a massa ficar translúcida e elástica.",
 "Estêncil de 1,5 mm sobre o Silpat. Espalhar em uma passada, tirar a placa reta."+extra,
 "Secar entre 60 e 70 °C até ficar dura e vítrea, ainda dobrável. Não deixar ficar crocante: é a umidade que estufa.",
 "Estufar na hora: grelha fina sobre o rescaldo da brasa, segundos de cada lado (ou forno bem quente). Nunca na fritadeira.",
 "Finalizar na saída."]
new=[
dict(id="G56",nome="Pele crocante · massa estufada",uso="Pele crocante da carta (≈ 50 g de massa crua por porção, ≈ 10 folhas)",alerg="Peixe (hondashi: conferir rótulo)",rend="≈ 3,4 kg de massa crua",
 grupos=[{"t":"Massa","itens":[it("Peixe cozido e desfiado (aparas do dia)","1","kg","colar de salmão e aparas; misturar aparas magras se não estufar"),it("Cebola","200","g","refogado"),it("Talo de cebolinha","100","g","refogado"),it("Alho","30","g","refogado"),it("Fumet quente","0,6","l","reduzido a 1/3 antes de medir"),it("Polvilho doce","1500","g","testar o azedo ao lado"),it("Sal","35","g",""),it("Hondashi","30","g","1% da massa, no lugar de parte do sal (estoque parado)")]},{"t":"Finalização","itens":[it("Pó roxo (G04)","","q.b."),it("Flor de sal","","q.b.")]}],
 passos=proc("(fumet reduzido com o refogado)"," Formas: folha 10 × 4 cm, elipse 7 × 4 cm, hexágono 5 cm (estêncil de 06/12)."),
 ponto="Estufada por igual, clara, quebra seca e leve.",atencao="Secou até crocante: não estufa. Gordura do salmão segura a expansão. Hondashi tem açúcar: vai na massa ou depois do fogo, nunca na brasa direta.",
 lote=lote([1,"kg","de peixe cozido limpo"],3400,"≈ 50 g de massa crua · ≈ 10 folhas","≈ 2 lotes por semana (estimativa)")),
dict(id="G57",nome="Crocante de polvo · tentáculo",uso="Cestinha de crocantes do mar (≈ 15 g de massa crua por cesta)",alerg="Molusco",rend="≈ 1,6 kg de massa crua",
 grupos=[{"t":"Massa","itens":[it("Polvo cozido (G27)","500","g","aparas e pontas, assadas para dar sabor"),it("Fumet quente","0,3","l","ou caldo do cozimento do polvo reduzido; gelatinoso: diluir se a massa ficar elástica"),it("Polvilho doce","750","g",""),it("Tinta de lula","16","g","1% da massa; subir até 2%"),it("Sal","15","g","")]}],
 passos=proc("(caldo do polvo)"," Forma: tentáculo 9 × 3 cm, ponta enrolada com no mínimo 4 mm."),
 ponto="Preto, estufado, ponta inteira.",atencao="A massa escura esconde a queima: tirar pelo tempo, não pela cor.",
 lote=lote([500,"g","de polvo cozido"],1600,"≈ 15 g de massa crua por cesta","≈ 1 lote por semana (estimativa)")),
dict(id="G58",nome="Crocante de lula · anel branco",uso="Cestinha de crocantes do mar (≈ 15 g de massa crua por cesta)",alerg="Molusco",rend="≈ 1,6 kg de massa crua",
 grupos=[{"t":"Massa","itens":[it("Lula","500","g","aparas branqueadas, sem assar"),it("Água","0,3","l","ou caldo claro, sem tostar"),it("Polvilho doce","750","g","só o doce: mais neutro"),it("Sal","15","g","")]}],
 passos=proc("(água ou caldo claro)"," Forma: disco de 5 cm no estêncil; furar a massa mole com cortador de 1,8 a 2 cm."),
 ponto="Branco, estufado, furo aberto.",atencao="Assar a lula escurece. O furo fecha ao estufar: testar 2 cm.",
 lote=lote([500,"g","de aparas de lula"],1600,"≈ 15 g de massa crua por cesta","≈ 1 lote por semana (estimativa)")),
dict(id="G59",nome="Crocante de camarão · C dourado",uso="Cestinha de crocantes do mar (≈ 15 g de massa crua por cesta)",alerg="Crustáceo",rend="≈ 1,6 kg de massa crua",
 grupos=[{"t":"Massa","itens":[it("Camarão","500","g","aparas, quebrado ou pequeno, cozido"),it("Cascas e cabeças de camarão","300","g","assadas, para o caldo; a casca não entra na massa"),it("Água","0,6","l","caldo das cascas reduzido a 0,3 l"),it("Polvilho doce","750","g",""),it("Sal","15","g","")]}],
 passos=proc("(caldo das cascas assadas)"," Forma: C de 5 × 4 cm com leque na cauda."),
 ponto="Laranja, estufado, cauda inteira.",atencao="Crustáceo por último no Silpat. Alérgeno na carta.",
 lote=lote([500,"g","de camarão cozido"],1600,"≈ 15 g de massa crua por cesta","≈ 1 lote por semana (estimativa)")),
]
for n in new:
    f=dict(base);f.update(n);f["notas"]="";F.append(f)
J['versao']='2026-12-06_v9'
json.dump(J,open(P,'w'),ensure_ascii=False,indent=1)
# livro.html
h=open('livro.html').read()
m=re.search(r'var ORIG=(\[.*?\]);',h,re.S);h=h[:m.start(1)]+json.dumps(F,ensure_ascii=False)+h[m.end(1):]
h=re.sub(r'var VERSAO="[^"]*";var VANT=\[([^\]]*)\]',lambda m:'var VERSAO="2026-12-06_v9";var VANT=['+m.group(1)+', "2026-12-06_v8"]',h,1)
h=re.sub(r'var MUDOU=\[[^\]]*\]','var MUDOU=["G25", "G56", "G57", "G58", "G59"]',h,1)
open('livro.html','w').write(h)
print('ok',len(F))
