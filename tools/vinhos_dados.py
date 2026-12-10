# Fisga · Vinho e prato · fonte única
# Carta de vinhos da casa (fechada) × cardápio V2 de 09/12/2026.
# Harmonização: SUGESTÃO de 10/12/2026, para validar com o sommelier e a chefe Isabela.
# Daqui saem admin/vinhos.html e a linha "Vinho" de cada prato no salão e no app de treino.

DATA = "10/12/2026"

# (seção, classe, [(ids dos pratos, nome, taça, garrafa, destaque, porquê)])
# taça/garrafa/destaque: (rótulo, preço em R$) · destaque pode ser None
HARMONIZACAO = [
("NO GELO", "frio", [
 (["ceviche"], "Ceviche", ("Pfaffmann Riesling", "60"), ("Garzón Reserva Albariño", "325"), ("Gorka Izagirre G22", "475"),
  "Leite de tigre pede acidez igual ou maior. Sem madeira, sem tanino. Sal e cítrico do Albariño e do Txakoli conversam com o coentro."),
 (["crudo"], "Crudo do peixe do dia", ("Pfaffmann Riesling", "60"), ("Château Dereszla Tokaji Furmint", "250"), ("Dampt Chablis Les Beaumonts", "545"),
  "Ponzu é umami e sal. Furmint seco e Chablis de inox são minerais e não apagam o peixe cru."),
 (["carpaccio"], "Carpaccio Fisga", ("Monólogo Chardonnay", "55"), ("Quinta do Cardo Branco", "225"), ("Le Grappin Aligoté", "715"),
  "Citronete e erva-doce pedem branco limpo. Com salmão, o Monólogo tem gordura para acompanhar."),
 (["tartar"], "Tártar de atum no patacone", ("Beyra Rosé", "45"), ("Garzón Estate Pinot Noir Rosé", "225"), ("Drappier Brut Nature Sans Soufre", "1.335"),
  "Atum é carne vermelha do mar. Pinot Noir em rosé ou em bolha segura a mostarda e a fritura do patacone."),
 (["tiradito"], "Tiradito de tucupi", ("Villaggio Conti Arancione", "35"), ("Bodega Privada Torrontés", "140"), ("Sepp Muster Gelber Muskateller", "760"),
  "A casca de laranja do vinho laranja faz ponte com a laranja-bahia. Torrontés e Muskateller são florais como a pimenta de cheiro."),
 (["caviar"], "Caviar de esturjão", ("Pfaffmann Riesling", "60"), ("Casa Valduga Premium Nature", "190"), ("Barrat-Masson Les Margannes", "1.505"),
  "Caviar pede bolha sem açúcar, em garrafa. Em taça, o Riesling."),
]),
("PRIMEIRO NA BRASA", "fogo", [
 (["espeto-misto"], "Espeto misto", ("Beyra Rosé", "45"), ("Garzón Estate Pinot Noir Rosé", "225"), ("Château Le Puy Rose-Marie", "1.490"),
  "Rosé seco segura o aioli de sumac, o defumado da bananeira e o vinagrete ao mesmo tempo."),
 (["eryngii"], "Espeto de cogumelo eryngii", ("Villaggio Conti Arancione", "35"), ("Lagarde Criolla", "230"), ("Jérôme Galeyrand Pinot Noir Antonin", "710"),
  "Missô e brasa pedem terra e fruta leve. Tinto pálido e fresco, ou laranja com tanino fino."),
 (["lula-grelhada"], "Lula grelhada inteira", ("Monólogo Chardonnay", "55"), ("Polvorete", "390"), ("Bonnet-Ponson Griblanc", "1.215"),
  "O molho é de vinho branco e vermute, cremoso. O Griblanc é o branco da carta que mais pede molho."),
]),
("QUENTES E BALCÃO", "fogo", [
 (["pao-camarao"], "Pão de camarão e alho", ("Monólogo Chardonnay", "55"), ("Cave Antiga Nature", "300"), ("Benoît Déhu Initiation", "1.460"),
  "Maionese defumada e manteiga de camarão. Bolha corta a gordura. Meunier vinoso segura o defumado."),
 (["camarao-frigideira"], "Camarão na frigideira", ("Monólogo Chardonnay", "55"), ("Bacalhôa Chardonnay", "390"), ("Morey-Coffinet Côte d’Or Chardonnay", "980"),
  "Manteiga de casca pede Chardonnay com madeira. Mesma gordura, mesmo tostado."),
 (["lula-dore"], "Lula à dorê", ("Pfaffmann Riesling", "60"), ("Casa Valduga Premium Nature", "190"), ("Gramona La Cuvée Aliances", "560"),
  "Fritura e tártaro: bolha seca limpa a boca a cada anel."),
 (["sliders"], "Trio de fish sliders", ("Beyra Rosé", "45"), ("Vinha Solo Chenin Blanc", "140"), ("Gorka Izagirre G22", "475"),
  "Empanado, abacate, hortelã e dedo-de-moça. Acidez alta e um pouco de fruta para o picante."),
 (["mexilhao"], "Mexilhão na panelinha", ("Pfaffmann Riesling", "60"), ("Quinta do Cardo Branco", "225"), ("Armand Heitz Aligoté", "550"),
  "Mexilhão no vinho branco é clássico com branco cortante."),
 (["sanduiche-polvo"], "Sanduíche de polvo", ("Novaia Valpolicella Classico", "55"), ("Envínate Albahra", "335"), ("Pequenos Rebentos Atlântico", "475"),
  "Polvo na brasa, pão de tinta, tomate assado: tinto leve, servido fresco."),
 (["pele"], "Pele crocante", ("Pfaffmann Riesling", "60"), ("Casa Valduga Premium Nature", "190"), ("Paul Chollet Crémant de Bourgogne Zéro", "485"),
  "Sal e crocante. Em taça, Riesling. Na mesa que pede garrafa, bolha."),
 (["croqueta"], "Croqueta de peixe", ("Monólogo Chardonnay", "55"), ("Cave Antiga Nature", "300"), ("Gramona La Cuvée Aliances", "560"),
  "Centro cremoso, casca frita, alioli. Bolha com longa autólise faz eco ao pão e à fritura."),
]),
("DA BRASA", "fogo", [
 (["peixe-p", "peixe-m", "peixe-g"], "Peixe na brasa P · M · G", ("Monólogo Chardonnay", "55"), ("Bico do Cabo", "335"), ("Morey-Coffinet Côte d’Or Chardonnay", "980"),
  "Pele estalada e gordura do peixe pedem branco com textura. Quem quer tinto: Pequenos Rebentos Atlântico (R$ 475), feito para peixe. Mesa de 4 com o G: Pfaffmann Riesling 1 L (R$ 325) ou Rocim Amphora 1 L (R$ 490)."),
 (["polvo"], "Polvo grelhado para dividir", ("Um Tintinho", "85"), ("Envínate Albahra", "335"), ("Jérôme Galeyrand Pinot Noir Antonin", "710"),
  "Azeite vermelho, brasa alta e banana-da-terra: tinto leve, fresco, pouco tanino."),
 (["ancho"], "Ancho na brasa", ("Royal Road Malbec", "35"), ("Rapariga da Quinta Tinto", "180"), ("Cavas de Weinert 2013", "750"),
  "Única carne da carta. É aqui que os tintos de peso trabalham."),
]),
("DA PANELA", "fogo", [
 (["vongole"], "Espaguete alle vongole", ("Pfaffmann Riesling", "60"), ("Giuliana Vicini Trebbiano d’Abruzzo", "160"), ("Dampt Chablis Les Beaumonts", "545"),
  "Alho, vinho branco, salsa. Branco italiano neutro ou Chablis salino. Nada que brigue com o vôngole."),
 (["caldeirada"], "Caldeirada na panela de barro", ("Beyra Rosé", "45"), ("Rocim Fresh from Amphora Branco 1 L", "490"), ("Sepp Muster Gräfin", "1.080"),
  "Tomate, açafrão e cabeça de peixe pedem corpo e textura. Rosé, talha ou laranja de longa maceração."),
]),
("DA HORTA", "frio", [
 (["nicoise"], "Salada niçoise", ("Beyra Rosé", "45"), ("Garzón Estate Pinot Noir Rosé", "225"), ("Château Le Puy Rose-Marie", "1.490"),
  "Anchova, azeitona e ovo: o par clássico é rosé seco."),
 (["brocolis"], "Brócolis grelhado com batatas", ("Villaggio Conti Arancione", "35"), ("Heinrich Naked White", "395"), None,
  "Verde tostado e vinagrete. Laranja e natural seguram o amargo da brasa."),
 (["pupunha"], "Palmito pupunha", ("Monólogo Chardonnay", "55"), ("Polvorete", "390"), ("Morey-Coffinet Côte d’Or Chardonnay", "980"),
  "Manteiga de limão e ervas: Chardonnay ou Godello com corpo."),
 (["salada-verde"], "Salada verde", ("Pfaffmann Riesling", "60"), ("Quinta do Cardo Branco", "225"), None,
  "Vinagrete de tangerina: branco cítrico e leve."),
]),
]

# linha "Vinho" de itens sem par próprio
OUTROS = {
 "pure-banana": "Segue o vinho do prato. A doçura da banana vai bem com branco de corpo (Monólogo) ou tinto leve.",
 "arroz-verde": "Segue o vinho do prato. Pipián e leite de tigre puxam para branco ácido (Riesling, Albariño).",
 "arroz-laranja": "Segue o vinho do prato. Moqueca puxa a mesa para o Arancione ou o rosé.",
 "farofa": "Segue o vinho do prato. Dendê puxa a mesa para o Arancione ou o rosé.",
 "batata-frita": "Segue o vinho do prato.",
 "arroz-branco": "Segue o vinho do prato.",
 "pure-batata": "Segue o vinho do prato.",
 "legumes": "Segue o vinho do prato.",
}
for _id in ["pudim", "sorbet", "namelaka", "banana-brasa", "merengue", "ilha"]:
    OUTROS[_id] = "Sem harmonização. A casa não trabalha vinho de sobremesa."

REGRAS = [
 ("Carta de vinhos fechada", "A carta é esta. A harmonização usa só o que está nela."),
 ("Bolha só em garrafa", "Espumante em taça perde muito. Em taça, só em evento (ex.: ostras)."),
 ("Sem vinho de sobremesa", "Difícil de vender. Os doces ficam sem par de vinho."),
 ("Peixe do dia muda o par", "Peixe magro e branco: Albariño, Chablis. Peixe gordo (atum, olhete, cavala): rosé ou tinto leve."),
 ("Guarnição muda o vinho", "Arroz laranja e farofa de dendê puxam para o Arancione ou o rosé. Arroz verde, para branco ácido."),
]
STATUS = "Regras da casa decididas em 10/12. Pares de vinho são sugestão, a validar com o sommelier e a chefe Isabela."

def _fmt(v):
    return f"{v[0]} (R$ {v[1]})"

def linha_vinho(_id):
    for _, _, itens in HARMONIZACAO:
        for ids, _, t, g, d, w in itens:
            if _id in ids:
                s = f"taça {_fmt(t)} · garrafa {_fmt(g)}"
                if d: s += f" · destaque {_fmt(d)}"
                return s + f". {w}"
    return OUTROS.get(_id)
