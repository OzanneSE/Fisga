# Pipián verde (G13) · 08/12/2026 · semente tostada e em maior quantidade, tomate verde e pimenta verde
import json,re
P='livro_receitas.json';J=json.load(open(P));F=J['fichas'];D={f['id']:f for f in F}
def it(i,q='',u='',o=''): return {"q":q,"u":u,"i":i,"o":o}
g=D['G13']
g.update({
 "rend":"≈ 5,5 kg (estimado, pesar no 1º lote)",
 "val":"A definir com o RT",
 "alerg":"Semente de abóbora (fora da lista obrigatória da Anvisa; avisar se perguntarem)",
 "fonte":"Receita de 16/11, ajustada em 08/12. Decidido pelo Fran: mais semente, tostada, tomate verde e pimenta. Quantidades, tempos, tostar na brasa e fritar o molho: proposta do assistente pela técnica geral do pipián, sem teste no Fisga.",
 "rev":"ajustada",
 "grupos":[
  {"t":"Torrado · 4 a 6 min","itens":[it("Semente de abóbora","600","g","crua, sem casca")]},
  {"t":"Tostado na brasa · 8 a 12 min","itens":[
    it("Tomate verde (tomatillo)","900","g","sem a palha, lavado"),
    it("Pimenta jalapeño","90","g","≈ 6 un; sem semente para menos ardência"),
    it("Cebola","300","g","em quartos"),
    it("Alho","120","g","com casca")]},
  {"t":"Cozido · 20 a 25 min","itens":[
    it("Talos e folhas de brócolis","1,5","kg"),
    it("Gengibre","15","g"),
    it("Água","1,5","l")]},
  {"t":"Para fritar o molho","itens":[it("Óleo vegetal","60","ml")]},
  {"t":"Cru · só no final","itens":[
    it("Cebolinha","300","g"),it("Coentro","300","g"),it("Azeite verde","300","g"),
    it("Pimenta de cheiro","","g","a definir"),it("Sal","","g","a definir")]}
 ],
 "passos":[
  "Semente: frigideira seca, fogo médio, mexendo sem parar até estufar, estalar e dourar de leve: 4 a 6 min. Espalhar na assadeira para parar de tostar.",
  "Tomate verde, pimenta, cebola e alho com casca na brasa ou na chapa bem quente, virando, até manchar de preto e o tomate amolecer e ficar verde-oliva: 8 a 12 min. Descascar o alho.",
  "Brócolis e gengibre em 1,5 l de água, fervura branda, até o talo ficar macio: 20 a 25 min. Guardar a água.",
  "Bater a semente com um pouco da água do brócolis até virar pasta lisa. Juntar o brócolis, os tostados e o resto da água. Bater bem liso.",
  "Passar em peneira média, não no chinois: o corpo vem da semente.",
  "Fritar o molho: óleo bem quente na panela larga, despejar de uma vez (respinga) e mexer. Baixar o fogo e cozinhar 10 a 15 min, mexendo, sem ferver forte, até napar a colher.",
  "Resfriar rápido em recipiente raso: de 60 a 10 °C em até 2 h.",
  "Frio: bater com cebolinha, coentro, azeite verde e pimenta de cheiro crus. Acertar o sal.",
  "Lote da semana: congelar a base do passo 7, sem ervas, em 3 sacos. Cada saco descongelado na câmara recebe ⅓ das ervas cruas e do azeite verde."
 ],
 "ponto":"Verde vivo, encorpado, gosto de semente tostada, ácido do tomate verde, picante leve.",
 "atencao":"Semente tostada demais amarga: tirar ao dourar de leve. Fervura forte separa o molho. Ervas cozidas deixam o verde pardo.",
 "notas":"Tomate verde aqui é o tomatillo mexicano (com palha), não o tomate comum verde. Confirmar fornecedor em SP antes do 1º lote."
})
l=g['lote'];l.update({"rt":"≈ 5,5 kg (estimado, pesar no 1º lote)","rq":5.5,"giro":"≈ 5,5 kg por semana",
 "obs":"Testar o congelamento da base no 1º lote: molho de semente pode separar ao descongelar; se separar, bater de novo antes das ervas."})
J['versao']='2026-12-08_v11'
json.dump(J,open(P,'w'),ensure_ascii=False,indent=1)
h=open('livro.html').read()
m=re.search(r'var ORIG=(\[.*?\]);',h,re.S);h=h[:m.start(1)]+json.dumps(F,ensure_ascii=False)+h[m.end(1):]
open('livro.html','w').write(h)
# ficha de montagem do arroz verde
h=open('fichas.html').read()
h=h.replace('"erros": "Ferver o pipián: verde pardo."','"erros": "Ferver o pipián: verde pardo e molho separado."')
open('fichas.html','w').write(h)
print('ok')
