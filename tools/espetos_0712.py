# 07/12 tarde: espetos ficam (Fran). Espeto no prato sobre folha de bananeira, potinho de vinagrete, alioli em cada pedaço.
import json,re
h=open('fichas.html').read();m=re.search(r'var F=(\[.*?\]);\s*var ',h,re.S);F=json.loads(m.group(1));I={f['id']:k for k,f in enumerate(F)}
FT="Espeto mantido, no prato sobre folha de bananeira, vinagrete em potinho e alioli em cada pedaço: decidido pelo Fran, 07/12."
F[I['p_forma']].update({"nome":"Folha de bananeira","porc":"padrão das saídas da brasa",
 "mise":["Folhas de bananeira cortadas no tamanho do prato e da travessa","Bandeja de folhas limpas, coberta, perto da grelha"],
 "passos":["Lavar folha por folha, higienizar como hortifrúti (solução e tempo do RT), enxaguar, secar, cortar.","No pedido: passar a folha 2 a 3 s na brasa, só até brilhar e amaciar.","Folha no prato quente; o prato vem por cima."],
 "mont":["Prato quente","Folha de bananeira","Proteína","Molhos e finalização do prato"],
 "ponto":"Folha verde-brilhante, perfumada, inteira.","erros":"Folha crua: dura e com gosto de mato. Muito tempo na brasa: rasga e queima.",
 "cuid":["Folha é de uso único: nunca volta.","Higienização e guarda da folha: com o RT."],
 "fonte":"Folha por baixo: direção do Fran, 07/12. Plano B se faltar folha: a decidir."})
F[I['e_misto']].update({"nome":"Espeto misto","pst":"C",
 "mise":["Camarão grande com rabo, lula em pedaços, pontas de polvo cozido (ver ficha do polvo)","Óleo de pimenta de cheiro e alho (G03)","Vinagrete de pimenta de cheiro (G15), 30 g em potinho","Alioli de sumac (G06) em bisnaga","Folha de bananeira (ficha da casa)","Limão"],
 "passos":["Ordem no espeto: camarão, lula, polvo, lula, camarão. Polvo no meio, que só aquece.","Cortes do mesmo tamanho para terminarem juntos.","Untar com G03. Brasa alta, 1 a 2 min por lado.","Folha passada na brasa no prato quente."],
 "mont":["Prato longo quente","Folha de bananeira","Espeto","Um ponto de alioli em cada pedaço","Potinho de vinagrete ao lado","Limão tostado"],
 "ponto":"Os três no ponto ao mesmo tempo. Alioli frio sobre a proteína quente, na saída.",
 "erros":"Camarão passa esperando o resto: cortes desiguais. Alioli antes da brasa ou muito cedo: derrete e escorre.",
 "cuid":["G03 é óleo com alho: refrigerado, lote pequeno, validade do RT."],
 "fonte":"Gramaturas de 26/11. "+FT+" Ordem e tempos: proposta, cronometrar."})
F[I['e_eryn']].update({"nome":"Espeto de cogumelo eryngii","pst":"C",
 "passos":["Espetar as rodelas.","Brasa média, 3 a 4 min por lado.","Pincelar o G05 só no fim (missô e melaço queimam).","Folha passada na brasa no prato quente."],
 "mont":["Prato longo quente","Folha de bananeira","Espeto","Fio de G05","Raspas de limão"],
 "fonte":"Carta de 21/11; G05. Espeto mantido e folha por baixo: Fran, 07/12. Vinagrete e alioli no eryngii: a confirmar (alioli leva ovo)."})
F[I['lula_grel']]['fonte']="Molho e gel decididos pelo Fran, 07/12. Gramaturas, prato e montagem: proposta do assistente."
for pid in ('polvo','peixe_p','peixe_m','peixe_g'):
    q=F[I[pid]];q['fonte']=q['fonte'].replace(" Folha por baixo: direção de 07/12, a validar com a pele (a pele fica para cima).","")
    if pid!='polvo': q['fonte']+=" Folha por baixo: proposta, a validar."
h=h[:m.start(1)]+json.dumps(F,ensure_ascii=False)+h[m.end(1):]
h=h.replace('"espetos": "Na forma"','"espetos": "Espetos"',1)
h=h.replace("(forma na brasa, folha de bananeira, molho da lula, partes do polvo)","(espetos sobre folha de bananeira, molho da lula, partes do polvo)",1)
open('fichas.html','w').write(h)
c=open('cardapio.html').read()
R=[('<div class="nome">Misto do mar na forma</div>','<div class="nome">Espeto misto</div>'),
('Camarão, lula e polvo marcados na brasa alta, cada um no seu tempo, e servidos juntos na forma de ferro sobre folha de bananeira. Vinagrete de pimenta de cheiro e aioli de sumac.',
 'Camarão, lula e polvo no mesmo espeto, cortados para chegar juntos ao ponto, sobre folha de bananeira. Aioli de sumac em cada pedaço e vinagrete de pimenta de cheiro ao lado.'),
('<div class="nome">Cogumelo eryngii na forma</div>','<div class="nome">Espeto de cogumelo eryngii</div>'),
('servido na forma sobre folha de bananeira. Raspas de limão.','sobre folha de bananeira. Raspas de limão.'),
('Grelha · na forma de ferro · aioli e vinagrete do garde-manger','Grelha · aioli e vinagrete do garde-manger')]
for a,b in R: assert c.count(a)==1,a; c=c.replace(a,b)
open('cardapio.html','w').write(c)
s=open('tools/salao_dados.py').read()
R=[('"Primeiro na brasa","Misto do mar na forma"','"Primeiro na brasa","Espeto misto"'),
('"Camarão, lula e polvo marcados na brasa alta, cada um no seu tempo, e servidos juntos na forma de ferro sobre folha de bananeira. Vinagrete de pimenta de cheiro e aioli de sumac."',
 '"Camarão, lula e polvo no mesmo espeto, cortados para chegar juntos ao ponto, sobre folha de bananeira. Aioli de sumac em cada pedaço e vinagrete de pimenta de cheiro ao lado."'),
('"Camarão, lula e polvo, cada um no ponto certo, chegam juntos na forma de ferro quente, sobre folha de bananeira. Vem com aioli de sumac e vinagrete de pimenta de cheiro."',
 '"Camarão, lula e polvo no mesmo espeto, sobre folha de bananeira, com um toque de aioli de sumac em cada pedaço e o vinagrete de pimenta de cheiro num potinho."'),
('"O ovo vem do aioli. Forma quente: avisar a mesa."','"O ovo vem do aioli."'),
('"Cogumelo eryngii na forma","R$ 38','"Espeto de cogumelo eryngii","R$ 38'),
('servido na forma sobre folha de bananeira. Raspas de limão. Vegetariano."','sobre folha de bananeira. Raspas de limão. Vegetariano."'),
('["Cogumelo eryngii na forma","Lula grelhada inteira","Misto do mar na forma","Pele crocante"]','["Espeto de cogumelo eryngii","Lula grelhada inteira","Espeto misto","Pele crocante"]'),
('do misto do mar na forma pede','do espeto misto pede'),('"Polvo grelhado para dividir","Misto do mar na forma"]','"Polvo grelhado para dividir","Espeto misto"]'),('aioli do misto do mar','aioli do espeto misto')]
for a,b in R: assert s.count(a)==1,a; s=s.replace(a,b)
open('tools/salao_dados.py','w').write(s)
L=json.load(open('livro_receitas.json'));D={f['id']:f for f in L['fichas']}
D['G03']['uso']=D['G03']['uso'].replace('Misto do mar na forma','Espeto misto')
D['G27']['uso']=D['G27']['uso'].replace('misto na forma','espeto misto')
json.dump(L,open('livro_receitas.json','w'),ensure_ascii=False,indent=1)
lh=open('livro.html').read();mm=re.search(r'var ORIG=(\[.*?\]);',lh,re.S);lh=lh[:mm.start(1)]+json.dumps(L['fichas'],ensure_ascii=False)+lh[mm.end(1):];open('livro.html','w').write(lh)
print('ok')
