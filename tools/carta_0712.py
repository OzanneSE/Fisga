# Atualização 07/12/2026 · fechamento das fichas de montagem
# - espetos viram "na forma" (direção do Fran, 07/12)
# - folha de bananeira por baixo nas saídas da brasa (direção do Fran; aplicação por prato: proposta)
# - lula grelhada com molho de vinho branco e vermute + gel de limão cravo (decidido pelo Fran, 07/12)
# - polvo grelhado só com a base grossa dos tentáculos; demais partes com destino (ideia do Fran; mapa: proposta)
# - fichas novas: ceviche, carpaccio, tártar, lula à dorê, caldo de boas-vindas, executivo completo
import json, re
P = 'fichas.html'
h = open(P).read()
m = re.search(r'var F=(\[.*?\]);\s*var ', h, re.S)
F = json.loads(m.group(1))
I = {f['id']: k for k, f in enumerate(F)}

FOLHA = "Folha de bananeira higienizada, passada na brasa"
FONTE_FORMA = "Forma na brasa no lugar do espeto e folha de bananeira por baixo: direção do Fran, 07/12. Ordem e tempos: proposta do assistente, cronometrar no teste."

# ---------- padrão da casa (seção nova, abre a página)
casa = [
 {"id": "p_forma", "sec": "casa", "nome": "Forma na brasa e folha de bananeira", "pst": "F", "porc": "padrão das saídas da brasa", "porst": "S",
  "mise": ["Formas de ferro (quantidade e tamanho a fechar na compra)", "Folhas de bananeira cortadas no tamanho da forma e da travessa", "Bandeja de folhas limpas, coberta, na grelha", "Prato ou tábua de apoio para a forma ir à mesa"],
  "passos": ["Folha: lavar folha por folha, higienizar como hortifrúti (solução e tempo do RT), enxaguar, secar, cortar.",
             "Na abertura da grelha: formas no canto da brasa para aquecer.",
             "No pedido: passar a folha 2 a 3 s na brasa, só até brilhar e amaciar. Assim ela perfuma e não racha.",
             "Proteína marcada direto na grelha, cada uma no seu tempo. A forma só recebe, junta e volta 30 s à brasa.",
             "Sai fumegando, na forma, sobre o apoio."],
  "mont": ["Apoio", "Forma quente", "Folha de bananeira", "Proteína", "Molhos e finalização do prato"],
  "ponto": "Folha verde-brilhante, perfumada, inteira. Forma chiando na mesa.",
  "erros": "Folha crua: fica dura e com gosto de mato. Folha muito tempo na brasa: rasga e queima. Forma fria: o prato chega morno.",
  "cuid": ["Folha é de uso único: nunca volta.", "Forma quente: salão avisa a mesa e leva com pegador.", "Higienização da folha e local de guarda: com o RT."],
  "alerg": "—", "fonte": FONTE_FORMA + " Plano B se faltar folha: papel manteiga, a decidir."},
 {"id": "p_caldo", "sec": "casa", "nome": "Caldo de boas-vindas", "pst": "C", "porc": "120 ml por comensal", "porst": "C",
  "mise": ["Fumet da casa (G12), acertado de sal", "Banho-maria ou panela no canto do fogão", "Xícaras ou copinhos aquecidos", "Concha de 120 ml"],
  "passos": ["Aquecer o lote do turno até ferver; manter quente acima de 60 °C.", "No sentar da mesa: uma concha por pessoa.", "Provar o sal a cada reposição: reduz e salga no banho-maria."],
  "mont": ["Xícara quente", "120 ml de caldo", "Finalização: a definir pelo Fran"],
  "ponto": "Quente, limpo, gosto de peixe sem amargor.",
  "erros": "Caldo fervendo horas: turva e amarga. Xícara fria.",
  "cuid": ["Manter acima de 60 °C (CVS 3/2026). Sobra do turno: descartar ou resfriar rápido conforme o RT."],
  "alerg": "peixe, sulfito (vinho)", "fonte": "Cortesia decidida em 05/12. Caldo único G12 (06/12). Vale para a carta e para o executivo."},
]

# ---------- no gelo: fichas que faltavam
gelo = [
 {"id": "ceviche", "sec": "gelo", "nome": "Ceviche", "pst": "C", "porc": "140 g de peixe + 50 ml de leite de tigre", "porst": "C",
  "mise": ["Peixe branco do dia em cubos de 2 cm, 140 g, a 2 °C", "Leite de tigre clássico (G52), gelado", "Cebola roxa em pluma, 20 g, na água gelada", "Dedo-de-moça em brunoise, 3 g", "Coentro em folhas", "Creme de abacate (G07)", "Chips de banana (G22), 50 g", "Canchita (G51), 5 g", "Tigela gelada"],
  "passos": ["Cubos no bowl gelado, sal.", "Leite de tigre, misturar 1 a 2 min: só o suficiente para a borda ficar opaca.", "Cebola escorrida, dedo-de-moça e coentro. Provar o ácido."],
  "mont": ["Tigela gelada", "Creme de abacate no fundo, em risco", "Peixe com o leite de tigre", "Cebola roxa por cima", "Coentro", "Canchita salpicada", "Chips de banana espetados de lado, na hora"],
  "ponto": "Borda branca, centro ainda translúcido. Ácido vivo, frio.",
  "erros": "Marinar antes do pedido: vira peixe cozido no limão. Chips dentro do caldo: amolecem.",
  "cuid": ["Cru: espécie e congelamento prévio pela regra do RT.", "Leite de tigre com peixe cru: lote do dia (G52)."],
  "alerg": "peixe", "fonte": "Gramaturas da carta de 03/12. Ordem de montagem e creme de abacate no fundo: proposta do assistente."},
 {"id": "carpaccio", "sec": "gelo", "nome": "Carpaccio Fisga", "pst": "C", "porc": "70 g de peixe + 15 ml de citronete", "porst": "C",
  "mise": ["Peixe branco ou salmão (ver lousa), bloco de 70 g", "Citronete (G53), agitado na hora", "Erva-doce laminada fina, 2 g, na água gelada", "Torradas de focaccia (G54), 4", "Flor de sal, pimenta-do-reino", "Prato raso gelado"],
  "passos": ["Bloco 15 min no freezer só para firmar (não congelar).", "Lâminas de 2 mm, faca com fio, um movimento.", "Ou: lâminas entre dois filmes, batidas leve até 1 mm."],
  "mont": ["Prato gelado", "Lâminas cobrindo o prato, sem sobrepor muito", "Citronete em fio", "Flor de sal e pimenta", "Erva-doce por cima", "4 torradas ao lado"],
  "ponto": "Fino, brilhante, frio. Citronete só na saída.",
  "erros": "Citronete cedo: cozinha o peixe. Lâmina grossa ou rasgada.",
  "cuid": ["Cru: regra do RT.", "Salmão: confirmar origem e congelamento."],
  "alerg": "peixe, glúten", "fonte": "Gramaturas da carta de 03/12; citronete do Fran (06/12). Técnica de corte: referência geral."},
 {"id": "tartar", "sec": "gelo", "nome": "Tártar de atum no patacone", "pst": "C", "porc": "80 g de atum + 20 g de creme do tartar + 2 patacones", "porst": "S",
  "mise": ["Atum em cubos de 0,5 cm, 80 g, a 2 °C (picar no dia)", "Creme do tartar (G10), 20 g", "Patacones (G24) na 1ª fritura", "Cebolinha picada", "Flor de sal"],
  "passos": ["2ª fritura do patacone no pedido, 185 °C.", "Atum e creme do tartar no bowl gelado, no último minuto.", "Montar já: patacone espera, tartar não."],
  "mont": ["Prato", "2 patacones", "40 g de tartar sobre cada um, em quenelle", "Cebolinha", "Flor de sal"],
  "ponto": "Patacone crocante embaixo, tartar frio e brilhante em cima.",
  "erros": "Tartar temperado cedo: escurece e solta água. Patacone frio: amolece.",
  "cuid": ["Atum: carne escura, risco de histamina fora do frio.", "Cru: regra do RT."],
  "alerg": "peixe, mostarda, glúten (molho inglês), leite e ovo (alioli)", "fonte": "Volta em 03/12. G10 e G24 do livro. Gramatura e 2 patacones: proposta do assistente, a fechar no teste."},
]

# ---------- primeiro na brasa: espetos viram forma
F[I['e_misto']] = {"id": "e_misto", "sec": "espetos", "nome": "Misto do mar na forma", "pst": "F", "porc": "2 camarões (≈ 80 g) + 40 g de lula + 20 g de polvo", "porst": "S",
  "mise": ["Camarão grande com rabo, lula em pedaços, pontas de polvo cozido (ver ficha do polvo)", "Óleo de pimenta de cheiro e alho (G03)", "Vinagrete de pimenta de cheiro (G15), 30 g", "Alioli de sumac (G06), 20 g", "Forma quente e folha de bananeira (ficha da casa)", "Limão"],
  "passos": ["Forma já quente no canto da brasa.", "Camarão na grelha alta, 1 a 2 min por lado. Lula 1 min por lado. Polvo só para tostar, 1 a 2 min.", "Cada um sai no seu ponto direto para a forma, sobre a folha passada na brasa.", "Forma 30 s na brasa para juntar."],
  "mont": ["Forma sobre o apoio", "Folha de bananeira", "Camarão, lula e polvo misturados, altos", "Vinagrete por cima", "Alioli em cumbuca ao lado", "Limão tostado"],
  "ponto": "Os três no ponto: camarão firme e brilhante, lula branca, polvo com crosta.",
  "erros": "Tudo junto na grelha: o camarão passa esperando o resto (o problema do espeto, resolvido pela forma). Folha esquecida na brasa.",
  "cuid": ["G03 é óleo com alho: refrigerado, lote pequeno, validade do RT.", "Forma quente: avisar a mesa."],
  "alerg": "crustáceo, molusco, ovo, mostarda", "fonte": "Gramaturas de 26/11. " + FONTE_FORMA + " Nome: proposta."}
F[I['e_eryn']] = {"id": "e_eryn", "sec": "espetos", "nome": "Cogumelo eryngii na forma", "pst": "F", "porc": "150 g de eryngii", "porst": "S", "veg": True,
  "mise": ["Eryngii em rodelas grossas de 2 cm, riscadas", "Azeite de missô, gengibre e alho (G05)", "Raspas de limão na hora", "Forma quente e folha de bananeira"],
  "passos": ["Rodelas direto na grelha, brasa média, 3 a 4 min por lado.", "Pincelar o G05 só no fim (missô e melaço queimam).", "Para a forma, sobre a folha. 30 s na brasa."],
  "mont": ["Forma sobre o apoio", "Folha de bananeira", "Rodelas em escama", "Fio de G05", "Raspas de limão"],
  "ponto": "Dourado, suculento, laqueado sem queimar.",
  "erros": "Pincelar cedo: queima.",
  "cuid": ["G05 leva alho cru em óleo: refrigerado, lote do dia.", "Vegetariano: grelha limpa ou lado separado do peixe."],
  "alerg": "soja (missô); vegetariano", "fonte": "Carta de 21/11; G05. " + FONTE_FORMA}
F[I['lula_grel']] = {"id": "lula_grel", "sec": "espetos", "nome": "Lula grelhada inteira", "pst": "F", "porc": "120 a 150 g de lula limpa + 60 ml de molho + 5 g de gel", "porst": "S",
  "mise": ["Lula inteira limpa, sem pele e sem pena, bem seca", "Corpo riscado em losango por fora, sem atravessar; tentáculos separados", "Azeite e flor de sal", "Molho de vinho branco e vermute (G60), quente no banho-maria", "Gel de limão cravo (G08) em bisnaga", "Tomilho fresco", "Prato fundo raso aquecido"],
  "passos": ["Secar de novo com papel na hora: lula molhada cozinha no vapor e não marca.", "Azeite e sal.", "Zona mais quente da brasa: 1 a 2 min por lado. Prensar com a espátula quando enrolar.", "Tentáculos junto, cerca de 1 min.", "Molho: conferir ponto de nappe; se engrossou, um fio de fumet."],
  "mont": ["Prato quente", "60 ml de molho no fundo", "Corpo inteiro com as marcas para cima", "Tentáculos ao lado", "5 gotas de gel de limão cravo sobre o molho", "Folhas de tomilho", "Fio de azeite"],
  "ponto": "Lula branca e macia com marca de brasa, sobre molho quente e brilhante. O gel corta a gordura.",
  "erros": "Brasa fraca ou tempo longo: borracha. Molho fervido depois do creme: talha ou fica pesado. Gel em cima da lula: escorre.",
  "cuid": ["G60 leva creme: manter acima de 60 °C no serviço; sobra resfriada rápido (regra do RT)."],
  "alerg": "molusco, leite, peixe (fumet), sulfito (vinho e vermute)", "fonte": "Molho e gel decididos pelo Fran, 07/12. Gramaturas, prato e montagem: proposta do assistente. Sem forma: molho cremoso não vai à forma quente."}

# ---------- quentes: lula à dorê
quentes = [{"id": "dore", "sec": "quentes", "nome": "Lula à dorê", "pst": "C", "porc": "150 g de anéis de lula + 30 g de molho tártaro", "porst": "S",
  "mise": ["Anéis de lula de 1 cm, 150 g, secos", "Farinha de trigo temperada com sal", "Ovos batidos", "Molho tártaro com picles (G11), 30 g", "Limão", "Fritadeira a 175 °C"],
  "passos": ["No pedido: farinha, bater o excesso, ovo, escorrer.", "Fritar 1 a 1,5 min, sem encher a cesta.", "Escorrer na grade. Sal na hora."],
  "mont": ["Cumbuca ou prato com papel", "Anéis altos", "Tártaro em cumbuca", "Meio limão"],
  "ponto": "Dourado claro, macio por dentro.",
  "erros": "Mais de 2 min: borracha. Empanar antes: a casca solta.",
  "cuid": ["Fritadeira compartilhada: aviso de glúten, ovo, peixe e crustáceo ao salão.", "Ovo cru do empanado: frito na hora, não guardar a mistura (regra do RT)."],
  "alerg": "molusco, glúten, ovo, mostarda", "fonte": "Volta em 05/12. Anéis de 150 g (etiquetas, 05/12). Tempos: referência geral, cronometrar."}]

# ---------- polvo: só a base grossa dos tentáculos
p = F[I['polvo']]
p.update({"pst": "F", "porc": "400 g de polvo cozido · só a base grossa dos tentáculos", "porst": "S"})
p['mise'][0] = "Base grossa dos tentáculos de polvo cozido (G27), cortada na altura em que o tentáculo afina, seca"
p['mont'] = ["Travessa quente", "Folha de bananeira passada na brasa", "Tentáculos em curva", "Fio de azeite vermelho", "40 g de vinagrete por cima", "Meio limão tostado", "Purê de banana à parte"]
p['cuid'] = ["Polvo cozido: 3 dias, etiqueta.", "Ao porcionar o lote: separar e etiquetar cada parte pelo destino (mapa abaixo)."]
p['erros'] = "Ressecar na brasa. Ponta fina no prato: seca e queima antes da base aquecer."
p['fonte'] = "Prato para dividir (16/11), purê à parte (26/11). Só algumas partes no prato: ideia do Fran, 07/12. Mapa de destinos e folha: proposta, pesar o rendimento no primeiro lote."
p['porn'] = "Mapa do polvo: base grossa → polvo para dividir · meio do tentáculo → sanduíche · pontas finas → misto na forma · cabeça e aparas → crocante (G57), arroz do mar do executivo e polvo à vinagrete (30 dias)."

for pid in ('peixe_p', 'peixe_m', 'peixe_g'):
    q = F[I[pid]]
    q['mont'] = [x for x in q['mont']]
    q['mont'].insert(1, "Folha de bananeira passada na brasa")
    q['fonte'] = q['fonte'] + " Folha por baixo: direção de 07/12, a validar com a pele (a pele fica para cima)."

# ---------- executivo (seção nova)
def ex(id, nome, porc, mise, passos, mont, ponto, erros, cuid, alerg, fonte, pst="C", porst="S"):
    return {"id": id, "sec": "exec", "nome": nome, "pst": pst, "porc": porc, "porst": porst, "mise": mise, "passos": passos, "mont": mont, "ponto": ponto, "erros": erros, "cuid": cuid, "alerg": alerg, "fonte": fonte}
PX = "Prato do executivo de 03/12. Gramaturas: proposta do assistente (porção de almoço), a fechar no teste e no custo."
execu = [
 ex("x_croq", "Entrada · croquete de peixe", "2 × 30 g + 10 g de alioli de sumac",
    ["Bolas de G30 empanadas", "Alioli de sumac (G06)", "Fritadeira a 175 °C"],
    ["Fritar como na croqueta da carta, cerca de 3 min.", "Escorrer, sal."],
    ["Prato pequeno", "2 croquetes", "Ponto de alioli ao lado"],
    "Casca fina, centro quente e cremoso.", "Óleo frio: encharca.", ["Mesma regra do RT da croqueta (G30)."], "peixe, glúten, ovo, leite, mostarda", PX),
 ex("x_cev", "Entrada · mini ceviche com chips", "70 g de peixe + 25 ml de leite de tigre + 20 g de chips",
    ["Mesma mise do ceviche da carta, em metade"], ["Igual ao ceviche: marinar só no pedido."],
    ["Copinho ou tigela pequena gelada", "Abacate no fundo", "Peixe e leite de tigre", "Cebola roxa, coentro, canchita", "Chips de lado"],
    "Borda opaca, centro translúcido.", "Marinar cedo.", ["Cru: regra do RT."], "peixe", PX),
 ex("x_tar", "Entrada · mini tártar de atum com torrada", "50 g de atum + 12 g de creme do tartar + 2 torradas",
    ["Atum picado no dia", "Creme do tartar (G10)", "Torradas de focaccia (G54)"], ["Misturar no último minuto."],
    ["Prato pequeno", "Tartar em quenelle", "2 torradas ao lado", "Cebolinha"],
    "Frio, brilhante.", "Temperar cedo: escurece.", ["Atum: histamina fora do frio. Cru: regra do RT."], "peixe, mostarda, glúten, leite, ovo", PX),
 ex("x_frango", "Principal · frango com salada, arroz verde e batatas coradas", "180 g de frango + 150 g de arroz verde + 120 g de batata + 30 g de folhas",
    ["Frango (corte a definir; proposta: sobrecoxa desossada, temperada na véspera)", "Arroz verde (G21 + G13)", "Batatas cozidas em cubos para corar", "Folhas e vinagrete de tangerina (G46)"],
    ["Frango na brasa média, pele para baixo até dourar; virar e terminar.", "Sonda: 75 °C no centro (CVS 3/2026).", "Batatas coradas na chapa ou no forno combinado.", "Arroz verde na hora."],
    ["Prato raso quente", "Arroz verde", "Frango fatiado ou inteiro, pele para cima", "Batatas", "Salada temperada na saída"],
    "Pele dourada, carne suculenta, 75 °C.", "Frango direto da geladeira: centro cru.", ["Frango sempre a 75 °C no centro. Tábua e faca separadas do cru do mar."], "peixe e leite (arroz verde), mostarda (vinagrete)", PX + " Corte do frango: falta decidir."),
 ex("x_ancho", "Principal · meio ancho com arroz, salada e purê de batata", "130 g de ancho + 120 g de arroz branco + 120 g de purê + 30 g de folhas",
    ["Meio ancho porcionado (130 g)", "Arroz branco (G20)", "Purê de batata (G18)", "Folhas e vinagrete (G46)", "Manteiga de ervas (G47)"],
    ["Mesma técnica do ancho da carta: brasa alta, ponto médio, descanso.", "Fatiar contra a fibra."],
    ["Prato raso quente", "Purê", "Arroz", "Ancho fatiado", "Lâmina de manteiga de ervas", "Salada"],
    "Rosado no centro, crosta marcada.", "Fatiar sem descanso: sangra no prato.", [], "leite, mostarda", PX + " Meio ancho: decidido em 26/11."),
 ex("x_tataki", "Principal · tataki de atum, vinagrete de feijão-verde e purê de banana", "100 g de atum + 40 g de vinagrete + 120 g de purê",
    ["Lombo de atum em bloco retangular", "Vinagrete de feijão-verde (receita a fechar)", "Purê de banana-da-terra (G17)"],
    ["Brasa alta: selar 20 a 30 s por lado.", "Gelo ou descanso curto, fatiar em 1 cm."],
    ["Prato raso", "Purê em risco", "Fatias de atum em leque, centro vermelho para cima", "Vinagrete por cima"],
    "Borda selada fina, centro cru e frio.", "Selar demais: cinza.", ["Centro cru: regra do RT para atum. Histamina fora do frio."], "peixe", PX + " Falta: receita do vinagrete de feijão-verde."),
 ex("x_arroz", "Principal · arroz do mar", "150 g de carnaroli base + 80 g de frutos do mar + 60 g de creme de pimentões + 120 ml de bisque",
    ["Carnaroli base (G21)", "Frutos do mar do dia (lula, camarão, aparas de polvo)", "Creme de pimentões (receita a fechar)", "Bisque de camarão (receita a fechar)", "Manteiga, salsa"],
    ["Bisque quente na frigideira, carnaroli, mexer até cremoso.", "Creme de pimentões.", "Frutos do mar salteados à parte e juntados no fim.", "Manteiga fora do fogo."],
    ["Prato fundo quente", "Arroz cremoso", "Frutos do mar por cima", "Salsa", "Fio de azeite"],
    "Cremoso, solto, frutos do mar macios.", "Frutos do mar cozidos no arroz: borracha.", ["Crustáceo: avisar o salão."], "crustáceo, molusco, leite, peixe", PX + " Falta: receitas do bisque e do creme de pimentões."),
 ex("x_rigatoni", "Principal · rigatoni com fonduta e cogumelos", "100 g de rigatoni seco + 80 g de fonduta + 80 g de cogumelos",
    ["Rigatoni seco", "Fonduta de queijo (receita a fechar)", "Cogumelos salteados", "Pimenta-do-reino"],
    ["Cozinhar al dente, água com sal.", "Fonduta aquecida sem ferver.", "Juntar massa e fonduta; cogumelos por cima."],
    ["Prato fundo quente", "Massa na fonduta", "Cogumelos", "Pimenta moída"],
    "Fonduta lisa, sem talhar.", "Ferver a fonduta: talha.", ["Vegetariano: confirmar que não leva caldo de peixe."], "glúten, leite (vegetariano)", PX + " Falta: receita da fonduta e qual queijo."),
 ex("x_ilha", "Sobremesa · ilha flutuante", "1/10 da forma de pudim de clara + 60 ml de creme inglês",
    ["Pudim de clara (G41)", "Creme inglês (G40)"], ["Porção menor que a da carta."],
    ["Prato fundo", "Creme inglês", "Ilha", "Caramelo"], "Ilha firme e úmida.", "—", [], "ovo, leite", PX),
 ex("x_pudim", "Sobremesa · mini pudim", "60 g", ["Mini pudins em forminha (receita do pudim da carta)"], ["Desenformar no pedido."],
    ["Prato pequeno", "Mini pudim", "Calda por cima"], "Liso, sem furos.", "Forno alto: furos.", [], "leite, ovo", PX),
 ex("x_cookie", "Sobremesa · cookie de frutas vermelhas", "1 cookie (gramatura a fechar)", ["Receita a fechar com o confeiteiro"], ["Aquecer 1 min no forno na saída (proposta)."],
    ["Prato pequeno", "Cookie"], "—", "—", [], "glúten, leite, ovo (a confirmar)", "Executivo de 03/12. Falta a receita."),
 ex("x_fruta", "Sobremesa · fruta do dia", "120 g de fruta limpa", ["Fruta da semana, cortada no turno"], ["Cortar no máximo para o turno."],
    ["Prato pequeno gelado", "Fruta", "Hortelã ou raspas de limão (proposta)"], "Fresca, gelada.", "Cortar de véspera.", ["Fruta cortada: refrigerada, validade do RT."], "—", PX),
]

# ---------- ordem final
out = casa[:]
for f in F:
    out.append(f)
    if f['id'] == 'caviar': out[-1:-1] = []  # mantém
# inserir gelo depois do caviar, dorê depois da cestinha
def ins_after(lst, aid, novos):
    k = [i for i, x in enumerate(lst) if x['id'] == aid][0]
    return lst[:k+1] + novos + lst[k+1:]
out = ins_after(out, 'caviar', gelo)
out = ins_after(out, 'cesta', quentes)
out += execu
h = h[:m.start(1)] + json.dumps(out, ensure_ascii=False) + h[m.end(1):]

# seções e textos
h = h.replace('var SEC=[["gelo"', 'var SEC=[["casa", "Padrão da casa", "Grelha · salão", "fogo"], ["gelo"', 1)
h = h.replace('["doces", "Doces", "Confeitaria prepara · garde-manger solta", ""]];',
              '["doces", "Doces", "Confeitaria prepara · garde-manger solta", ""], ["exec", "Almoço executivo", "Terça a sexta · gramaturas de almoço a fechar", "frio"]];', 1)
h = h.replace('var CURTO={"gelo"', 'var CURTO={"casa": "Casa", "gelo"', 1)
h = h.replace('"espetos": "Espetos"', '"espetos": "Na forma"', 1)
h = h.replace('"doces": "Doces"};', '"doces": "Doces", "exec": "Executivo"};', 1)
h = h.replace('<div class="sub">Fichas · v1 · 02/12</div>', '<div class="sub">Fichas · v2 · 07/12</div>', 1)
h = h.replace("'A carta decidida em 01/12, prato por prato:", "'Todos os pratos do cardápio de abertura e do executivo, com as mudanças de 07/12 (forma na brasa, folha de bananeira, molho da lula, partes do polvo):", 1)
h = h.replace("Base: cardápio completo de 30/11 com as decisões até 02/12.", "Base: carta de 01/12, crudos e executivo de 03/12, decisões até 07/12.", 1)
assert h.count('"exec"') >= 2 and h.count('"casa"') >= 2
open(P, 'w').write(h)

# ---------- cardápio público
c = open('cardapio.html').read()
R = [
 ('<div class="nome">Espeto misto</div>', '<div class="nome">Misto do mar na forma</div>'),
 ('Camarão, lula e polvo no mesmo espeto, cortados para chegar juntos ao ponto. Brasa alta, aioli de sumac e vinagrete de pimenta de cheiro.',
  'Camarão, lula e polvo marcados na brasa alta, cada um no seu tempo, e servidos juntos na forma de ferro sobre folha de bananeira. Vinagrete de pimenta de cheiro e aioli de sumac.'),
 ('<div class="nome">Espeto de cogumelo eryngii</div>', '<div class="nome">Cogumelo eryngii na forma</div>'),
 ('Eryngii em rodelas grossas, laqueado na brasa com azeite de missô, gengibre e alho. Raspas de limão na saída. Vegetariano.',
  'Eryngii em rodelas grossas, laqueado na brasa com azeite de missô, gengibre e alho, servido na forma sobre folha de bananeira. Raspas de limão. Vegetariano.'),
 ('Lula inteira, riscada, na zona mais quente da brasa por poucos minutos. Azeite de pimenta de cheiro e alho, limão tostado.</div><div class=meta>120 a 150 g · contém molusco</div>',
  'Lula inteira, riscada, na zona mais quente da brasa por poucos minutos, sobre molho cremoso de vinho branco, vermute e tomilho. Gotas de gel de limão cravo.</div><div class=meta>120 a 150 g · contém molusco, leite, peixe</div>'),
 ('Tentáculos cozidos devagar e finalizados na brasa alta, azeite vermelho',
  'Só a parte grossa dos tentáculos, cozida devagar e finalizada na brasa alta sobre folha de bananeira, azeite vermelho'),
 ('<h3>PRIMEIRO NA BRASA</h3><div class="subtitulo">Grelha · aioli e vinagrete do garde-manger</div>',
  '<h3>PRIMEIRO NA BRASA</h3><div class="subtitulo">Grelha · na forma de ferro · aioli e vinagrete do garde-manger</div>'),
 ('gramatura a fechar na ficha · contém peixe, mostarda, glúten', '80 g de atum · 2 patacones (a validar) · contém peixe, mostarda, glúten, leite, ovo'),
 ('CRUDOS E EXECUTIVO 03/12/2026', 'CRUDOS E EXECUTIVO 03/12/2026 · BRASA 07/12/2026'),
]
for a, b in R:
    assert c.count(a) == 1, a
    c = c.replace(a, b)
open('cardapio.html', 'w').write(c)

# ---------- livro de receitas: G60 e usos
L = json.load(open('livro_receitas.json')); LF = L['fichas']; D = {f['id']: f for f in LF}
def it(i, q='', u='', o=''): return {"q": q, "u": u, "i": i, "o": o}
LF.append({"id": "G60", "nome": "Molho de vinho branco e vermute", "cat": "Caldos e molhos", "praca": "Guarnições", "origem": "mix",
 "rend": "≈ 1,2 L", "val": "3 dias refrigerado (proposta) · RT", "uso": "Lula grelhada inteira: 60 ml",
 "alerg": "Leite · peixe (fumet) · sulfito (vinho e vermute)",
 "fonte": "Ingredientes do Fran, 07/12: vinho branco, cebola, tomilho, creme de leite, caldo de peixe, vermute. Quantidades e método (redução clássica): proposta do assistente, a fechar no teste.",
 "grupos": [{"t": "Redução", "itens": [it("Manteiga", "40", "g", "proposta"), it("Cebola em brunoise", "300", "g", ""), it("Tomilho fresco", "10", "g", "ramos"),
   it("Vinho branco seco", "500", "ml", ""), it("Vermute seco", "200", "ml", "")]},
   {"t": "Molho", "itens": [it("Fumet da casa (G12)", "1", "l", ""), it("Creme de leite fresco 35%", "1", "l", ""), it("Sal", "", "q.b.", "")]}],
 "passos": ["Suar a cebola na manteiga com o tomilho, sem dourar.", "Vinho e vermute; reduzir a 1/4.", "Fumet; reduzir à metade.", "Creme; ferver baixo até cobrir as costas da colher.", "Coar apertando. Sal. Resfriar rápido em banho de gelo e etiquetar."],
 "ponto": "Nappe leve, brilhante, ácido do vinho no fundo e perfume do vermute.",
 "atencao": "No serviço: banho-maria acima de 60 °C, sem ferver (pesa e pode talhar). Reaquecer só a porção do turno.",
 "notas": "", "rev": "base",
 "lote": {"anc": [1, "l", "de creme de leite"], "rq": 1.2, "ru": "L", "rp": "≈", "rt": "≈ 1,2 L", "giro": "≈ 20 porções de 60 ml", "cob": "3 dias (proposta)", "freq": "2× por semana", "guarda": "Pote, câmara; turno no banho-maria", "fator": 1}})
D['G08']['uso'] = "Lula grelhada inteira: 5 g em gotas sobre o molho (07/12)"
D['G03']['uso'] = "Misto do mar na forma · creme de abacate · aioli de vinho branco (vieira, depois)"
D['G27']['uso'] = "Base grossa dos tentáculos → polvo para dividir · meio → sanduíche · pontas → misto na forma · cabeça e aparas → crocante (G57), arroz do mar do executivo, polvo à vinagrete (30 dias)"
D['G12']['uso'] = D['G12']['uso'] + " · molho da lula (G60)"
L['versao'] = '2026-12-07_v10'
json.dump(L, open('livro_receitas.json', 'w'), ensure_ascii=False, indent=1)
lh = open('livro.html').read()
mm = re.search(r'var ORIG=(\[.*?\]);', lh, re.S); lh = lh[:mm.start(1)] + json.dumps(LF, ensure_ascii=False) + lh[mm.end(1):]
lh = re.sub(r'var VERSAO="[^"]*";var VANT=\[([^\]]*)\]', lambda x: 'var VERSAO="2026-12-07_v10";var VANT=[' + x.group(1) + ', "2026-12-06_v9"]', lh, 1)
lh = re.sub(r'var MUDOU=\[[^\]]*\]', 'var MUDOU=["G60", "G08", "G27"]', lh, 1)
open('livro.html', 'w').write(lh)
print(len(out), 'fichas')
