import json,re
h=open('fichas.html').read()
m=re.search(r'var F=(\[.*?\]);\s*var ',h,re.S)
F=json.loads(m.group(1))
i=[k for k,f in enumerate(F) if f.get('id')=='pele'][0]
F[i]={"id":"pele","sec":"quentes","nome":"Pele crocante","pst":"C","porc":"≈ 50 g de massa crua · ≈ 10 folhas estufadas","porst":"S",
 "mise":["Folhas secas da massa de pele (G56), cortadas no estêncil","Pó roxo (G04), flor de sal","Limão","Grelha fina sobre o rescaldo da brasa"],
 "passos":["Folha seca, dura e vítrea (60 a 70 °C), nunca crocante antes de estufar.","Na grelha fina sobre o rescaldo, segundos de cada lado, até estufar por igual. Forno bem quente é o plano B.","Pó roxo e flor de sal na saída."],
 "mont":["Cone ou cumbuca","Folhas altas","Pó roxo","Cunha de limão"],
 "ponto":"Estufada por igual, clara, quebra seca e leve.","erros":"Folha seca demais: não estufa. Esqueceu no rescaldo: queima. Hondashi direto na brasa: o açúcar queima.",
 "cuid":["Não vai à fritadeira (decidido pelo Fran, 06/12).","Rescaldo com dono e hora para retirar.","Folha seca: pote com sílica, etiqueta; validade com o RT."],
 "alerg":"peixe","fonte":"Fran, 06/12: massa de peixe e polvilho, sem fritadeira. Proporção e estêncil: proposta do assistente (G56)."}
F.insert(i+1,{"id":"cesta","sec":"quentes","nome":"Cestinha de crocantes do mar","pst":"F","porc":"≈ 15 g de massa crua de cada · polvo, lula e camarão","porst":"S",
 "mise":["Folhas secas: tentáculo de polvo (G57), anel de lula (G58), C de camarão (G59)","Flor de sal, pó roxo (G04) só no camarão e no polvo","Cestinha"],
 "passos":["Estufar no rescaldo pela ordem: lula, polvo, camarão.","Lula: tirar ainda branca. Polvo: pelo tempo, a cor esconde a queima.","Flor de sal na saída."],
 "mont":["Cestinha","Lula, polvo e camarão misturados, altos","Flor de sal"],
 "ponto":"Cada forma reconhecível, estufada e seca.","erros":"Anel com furo fechado. Lula tostada. Camarão queimado na cauda.",
 "cuid":["Alérgenos: molusco e crustáceo. Avisar o salão.","Massas e potes separados; crustáceo por último.","Folha seca: validade com o RT."],
 "alerg":"molusco, crustáceo","fonte":"Ideia do Fran, 06/12. Formas, proporção e porção: proposta do assistente. Preço a definir."})
h=h[:m.start(1)]+json.dumps(F,ensure_ascii=False)+h[m.end(1):]
open('fichas.html','w').write(h)
c=open('cardapio.html').read()
a='<div class="desc">Pele do peixe do dia, seca na casa e estufada na hora. Flor de sal, curry roxo e limão.</div><div class=meta>≈ 30 g · contém peixe</div></div>'
b='<div class="desc">Crocante de peixe do dia e polvilho, em forma de pele, estufado na brasa. Pó roxo, flor de sal e limão.</div><div class=meta>≈ 10 folhas · contém peixe</div></div>'
b+='<div class="item"><div class="linha"><div class="nome">Cestinha de crocantes do mar</div><div class="preco a">a definir</div></div><div class="desc">Polvo, lula e camarão em crocantes estufados na brasa, cada um na forma do bicho: tentáculo escuro com tinta, anel branco e camarão dourado.</div><div class=meta>porção a fechar · contém molusco, crustáceo</div></div>'
assert c.count(a)==1;open('cardapio.html','w').write(c.replace(a,b))
print('ok')
