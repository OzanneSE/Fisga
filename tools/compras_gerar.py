# Gera compras.html: carta → fichas por porção → bases do livro (lotes) → insumos com perda.
# Rodar na raiz do repositório: python3 tools/compras_gerar.py
import json,re,unicodedata
VERSAO='v3 · 06/12'
F=json.load(open('livro_receitas.json'))['fichas']
# ---------- insumos crus: nome canônico, categoria, unidade
INS={}
def I(c,u,l):
    for n in l: INS[n]=[c,u]
I('pescado','g',['Peixe do dia (lombo, cru)','Peixe inteiro (brasa)','Peixe dos sliders','Atum','Carapau ou anchova','Peixe da caldeirada','Peixe do executivo','Colar de salmão','Aparas de peixe (da limpeza)'])
I('frutos','g',['Camarão grande','Camarão','Lula','Polvo cru','Mexilhão','Vôngole','Cascas e cabeças de camarão','Tinta de lula'])
I('frutos','un',['Caviar, lata 15 g'])
I('carnes','g',['Ancho','Frango (sobrecoxa)'])
I('horti','g',['Tomate verde (tomatillo)','Pimenta jalapeño','Limão','Limão cravo','Laranja-bahia','Tangerina','Maracujá','Cebola roxa','Cebola','Ciboulette','Cebolinha','Coentro','Hortelã','Salsa','Manjericão','Endro','Alho','Alho-poró','Tomate','Rúcula','Alface','Agrião','Folhas','Funcho','Pepino','Cenoura','Couve','Salsão','Brócolis','Talos e folhas de brócolis','Batata','Banana-da-terra','Abacate','Inhame','Cogumelo eryngii','Cogumelo paris','Palmito pupunha','Legumes da estação','Gengibre','Pimenta de cheiro','Pimenta dedo-de-moça','Pimentão vermelho','Pimentão amarelo','Mirtilo','Polpa de cajá','Fruta do dia'])
I('horti','un',['Manga','Limão siciliano'])
I('lat','g',['Manteiga','Queijo coalho','Creme de leite','Iogurte natural','Gema pasteurizada'])
I('lat','ml',['Leite'])
I('lat','un',['Ovo'])
I('seco','g',['Panko','Farinha de trigo','Farinha de mandioca','Polvilho doce','Polvilho azedo','Amido de milho','Açúcar','Açúcar de confeiteiro','Albumina','Bicarbonato','Fermento biológico','Gelatina sem sabor','Ágar-ágar','Cacau em pó','Chocolate 70%','Chocolate branco','Castanha-do-pará','Semente de abóbora','Semente de mostarda','Mostarda de Dijon','Missô','Tahine negro','Katsuobushi','Kombu','Glutamato','Hondashi','Sal','Flor de sal','Colorau','Páprica doce','Páprica defumada','Sumac','Hibisco em pó','Casca de cebola roxa em pó','Azeitona preta','Melaço','Leite condensado','Milho chulpe','Carvão ativado alimentício','Arroz carnaroli','Arroz agulhinha','Espaguete','Rigatoni','Feijão-verde','Açafrão','Canela em pau','Louro'])
I('seco','ml',['Azeite','Óleo vegetal','Óleo de fritura','Dendê','Vinho branco','Cachaça','Vinagre de arroz','Vinagre de maçã','Shoyu','Mirin','Molho inglês','Tabasco','Leite de coco','Tucupi','Cerveja lager','Caldo de legumes'])
I('pao','un',['Pão de cebolinha','Pão preto','Pão de leite','Pão achatado','Torrada de focaccia'])
I('conf','un',['Pudim (porção)','Sorbet (porção, comprado)','Cookie de frutas vermelhas'])
# ---------- bases do livro (nome do livro; G12 = Caldo de peixe)
SKIP_LOTE={'G12','G25','G32','G54'}   # caldo: balanço de aparas; telha: sob demanda; pão preto e pães: padaria
BNOME={'G12':'Caldo de peixe'}
BASE={}  # id -> nome
for f in F: BASE[f['id']]=BNOME.get(f['id'],f['nome'])
NOMEB={v:k for k,v in BASE.items()}
def bunid(f):
    l=f.get('lote') or {};ru=(l.get('ru') or '').lower();rq=l.get('rq')
    if f['id']=='G04': return 'g',250
    if rq is None or not ru: return None,None
    rq=float(rq)
    return {'g':('g',rq),'kg':('g',rq*1000),'ml':('ml',rq),'l':('ml',rq*1000),'un':('un',rq)}.get(ru,(None,None))
PRACA_T={'Grelha':'G','Garde-manger':'GM','Guarnições':'E','Entremetier':'E','Confeitaria':'C'}
# ---------- normalização de ingredientes do livro
def sem(s): return unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()
def ref_base(nome):
    m=re.search(r'\((G\d\d)\)',nome)
    if m: return BASE[m.group(1)]
    s=sem(nome)
    if s.startswith('fumet'): return 'Caldo de peixe'
    if s in ('alioli da casa','maionese de gema pasteurizada') or s.startswith('alioli basico'): return BASE['G55']
    if s.startswith('maionese de camarao defumado'): return BASE['G29']
    if s=='azeite verde': return BASE['G02']
    if s=='azeite vermelho': return BASE['G01']
    if s.startswith('oleo de pimenta de cheiro'): return BASE['G03']
    if s=='dashi frio': return 'Dashi'
    if s.startswith('polvo cozido'): return BASE['G27']
    return None
R=[ # (regex sobre nome sem acento, canônico, fator de unidade)  fator converte a unidade do livro para a do insumo
 (r'^agua',None),(r'^sal para|^sal \(pre|^sal fino|^sal$','Sal'),(r'^flor de sal','Flor de sal'),
 (r'^alho-poro','Alho-poró'),(r'^alho','Alho'),(r'casca de cebola roxa','Casca de cebola roxa em pó'),(r'^cebola roxa','Cebola roxa'),(r'^cebolete|cebolinha','Cebolinha'),(r'^cebola','Cebola'),
 (r'^coentro','Coentro'),(r'salsinha|^salsa','Salsa'),(r'^salsao','Salsão'),(r'manjericao','Manjericão'),(r'^endro','Endro'),
 (r'pimenta de cheiro','Pimenta de cheiro'),(r'pimenta picante','Pimenta dedo-de-moça'),(r'pimentao vermelho','Pimentão vermelho'),(r'pimentao amarelo','Pimentão amarelo'),
 (r'^tomate verde','Tomate verde (tomatillo)'),(r'jalapeno','Pimenta jalapeño'),(r'^tomate','Tomate'),(r'limao cravo','Limão cravo'),(r'limao siciliano','Limão siciliano'),(r'^suco de limao','Limão'),(r'laranja','Laranja-bahia'),(r'tangerina','Tangerina'),(r'maracuja','Maracujá'),
 (r'^manga','Manga'),(r'abacate','Abacate'),(r'banana-da-terra','Banana-da-terra'),(r'^batata','Batata'),(r'picles de cenoura|^cenoura','Cenoura'),(r'picles de pepino|^pepino','Pepino'),
 (r'^couve','Couve'),(r'^gengibre','Gengibre'),(r'talos e folhas de brocolis','Talos e folhas de brócolis'),(r'^inhame','Inhame'),(r'mirtilo','Mirtilo'),(r'polpa de caja','Polpa de cajá'),
 (r'hibisco','Hibisco em pó'),(r'^sumac','Sumac'),(r'azeitona preta','Azeitona preta'),
 (r'leite de coco','Leite de coco'),(r'leite condensado','Leite condensado'),(r'^leite','Leite'),(r'creme de leite','Creme de leite'),(r'^manteiga','Manteiga'),(r'iogurte','Iogurte natural'),
 (r'gema pasteurizada','Gema pasteurizada'),(r'^gemas|^claras|^ovo','Ovo'),(r'^clara$','Ovo'),(r'albumina','Albumina'),
 (r'dende','Dendê'),(r'^azeite','Azeite'),(r'oleo para fritura','Óleo de fritura'),(r'^oleo','Óleo vegetal'),
 (r'vinho branco','Vinho branco'),(r'cachaca','Cachaça'),(r'vinagre de arroz','Vinagre de arroz'),(r'vinagre de maca','Vinagre de maçã'),(r'shoyu','Shoyu'),(r'mirin','Mirin'),(r'molho ingles','Molho inglês'),(r'tabasco','Tabasco'),
 (r'tahine negro','Tahine negro'),(r'misso','Missô'),(r'mostarda de dijon','Mostarda de Dijon'),(r'semente de mostarda','Semente de mostarda'),(r'katsuobushi','Katsuobushi'),(r'kombu','Kombu'),(r'glutamato','Glutamato'),(r'hondashi','Hondashi'),
 (r'acucar de confeiteiro','Açúcar de confeiteiro'),(r'^acucar','Açúcar'),(r'amido de milho','Amido de milho'),(r'bicarbonato','Bicarbonato'),(r'fermento','Fermento biológico'),(r'^gelatina','Gelatina sem sabor'),(r'agar','Ágar-ágar'),
 (r'farinha de trigo','Farinha de trigo'),(r'farinha de mandioca','Farinha de mandioca'),(r'polvilho doce','Polvilho doce'),(r'polvilho azedo','Polvilho azedo'),(r'^panko','Panko'),
 (r'arroz agulhinha','Arroz agulhinha'),(r'carnaroli','Arroz carnaroli'),(r'cacau','Cacau em pó'),(r'chocolate 70','Chocolate 70%'),(r'chocolate branco','Chocolate branco'),(r'castanha-do-para','Castanha-do-pará'),(r'semente de abobora','Semente de abóbora'),
 (r'colorau','Colorau'),(r'paprica doce','Páprica doce'),(r'paprica defumada','Páprica defumada'),(r'melaco','Melaço'),(r'milho peruano','Milho chulpe'),(r'carvao ativado','Carvão ativado alimentício'),(r'canela','Canela em pau'),(r'^louro','Louro'),
 (r'cerveja','Cerveja lager'),(r'caldo de legumes','Caldo de legumes'),(r'tucupi','Tucupi'),(r'tinta de lula','Tinta de lula'),
 (r'colar de salmao','Colar de salmão'),(r'peixe cozido e desfiado','Aparas de peixe (da limpeza)'),(r'peixe escuro','Peixe dos sliders'),(r'peixe maturado','Peixe do dia (lombo, cru)'),
 (r'polvo descongelado','Polvo cru'),(r'cascas e cabecas de camarao','Cascas e cabeças de camarão'),(r'^camarao','Camarão'),(r'^lula','Lula'),
]
def conv(q,u,canon,nome):
    u=(u or '').lower();s=sem(nome);cu=INS[canon][1]
    if u in ('','q.b.','pitada'): return None
    k={'g':1,'kg':1000,'ml':1,'l':1000,'un':1,'maco':100,'maço':100}.get(u)
    if k is None: return None
    v=q*k
    if u=='un' and cu=='g':
        v=q*{'Banana-da-terra':300,'Laranja-bahia':250,'Ovo':50}.get(canon,100)
    if u in ('g','kg','ml','l','maco','maço') and cu=='un':
        if canon=='Ovo': v=v/(18 if 'gema' in s else 30)
        else: return None
    if canon in ('Limão','Limão cravo','Laranja-bahia','Tangerina') and s.startswith('suco'): v=v*2.5   # suco ≈ 40% do peso da fruta
    if canon=='Maracujá': v=v*3
    return v
FALTOU=set()
def ingr(item):
    nome=item['i'];b=ref_base(nome)
    try: q=float(str(item['q']).replace('≈','').replace(',','.').strip())
    except: return None
    if b: return (b,q*{'kg':1000,'l':1000}.get((item['u'] or '').lower(),1))
    s=sem(nome)
    for rx,*c in R:
        if re.search(rx,s):
            if c[0] is None: return None
            v=conv(q,item['u'],c[0],nome);return (c[0],v) if v else None
    FALTOU.add(nome);return None
LOTE={};BPRACA={};BUNI={}
for f in F:
    n=BASE[f['id']];BPRACA[n]=PRACA_T.get(f.get('praca'),'E')
    u,r=bunid(f);BUNI[n]=u or 'g'
    if f['id'] in SKIP_LOTE or not r: continue
    its={}
    for g in f['grupos']:
        for it in g['itens']:
            x=ingr(it)
            if x: its[x[0]]=its.get(x[0],0)+x[1]
    if its: LOTE[n]={'r':round(r,1),'i':[[k,round(v,1)] for k,v in its.items()],'id':f['id']}
UOVR={'G52':'ml','G50':'ml'}
for f in F:
    if f['id'] in ('G32','G54'): continue
    n=BASE[f['id']];INS[n]=['casa',UOVR.get(f['id'],BUNI[n])]
for x in ['Dashi','Tomate assado','Creme de pimentões','Bisque de camarão','Fonduta de queijo']: INS[x]=['casa','ml' if x in('Dashi','Bisque de camarão') else 'g']; BPRACA.setdefault(x,'E')
B=lambda i:BASE[i]
# ---------- carta (cardápio de 06/12). [id, nome, seção, praça, mix/100 pax, venda R$, ficha [[item, qtd, F|P]], nota]
PR=[
['ceviche','Ceviche','gelo','GM',10,62,[['Peixe do dia (lombo, cru)',140,'F'],[B('G52'),50,'F'],['Cebola roxa',20,'F'],['Pimenta dedo-de-moça',3,'F'],[B('G22'),50,'F'],[B('G51'),5,'F'],[B('G07'),20,'P'],['Coentro',2,'P']]],
['crudo','Crudo do peixe do dia','gelo','GM',8,58,[['Peixe do dia (lombo, cru)',80,'F'],[B('G44'),15,'F']]],
['carpaccio','Carpaccio Fisga','gelo','GM',6,56,[['Peixe do dia (lombo, cru)',70,'F'],[B('G53'),15,'F'],['Funcho',2,'F'],['Torrada de focaccia',4,'F']]],
['tartar','Tártar de atum no patacone','gelo','GM',8,58,[['Atum',80,'P'],[B('G24'),2,'P'],[B('G10'),20,'P'],['Cebola roxa',10,'P'],['Ciboulette',2,'P']]],
['tiradito','Tiradito de tucupi','gelo','GM',8,62,[['Peixe do dia (lombo, cru)',100,'F'],[B('G16'),60,'F'],[B('G02'),5,'P'],['Pimenta de cheiro',3,'P'],['Coentro',2,'P'],['Caldo de peixe',20,'P']]],
['caviar','Caviar de esturjão','gelo','GM',1,380,[['Caviar, lata 15 g',1,'F']]],
['e_misto','Espeto misto','espetos','G',8,58,[['Camarão grande',60,'P'],['Lula',40,'F'],[B('G27'),20,'F'],[B('G06'),25,'P'],[B('G15'),30,'P']]],
['e_eryn','Espeto de cogumelo eryngii','espetos','G',3,38,[['Cogumelo eryngii',150,'F'],[B('G05'),15,'P'],['Limão',5,'P']]],
['lula_gr','Lula grelhada inteira','espetos','G',6,74,[['Lula',150,'F'],[B('G03'),15,'P'],['Limão',15,'P']]],
['pao_cam','Pão de camarão e alho','quentes','E',15,None,[['Pão de leite',1,'F'],[B('G29'),80,'F'],['Camarão',30,'F'],[B('G28'),15,'F'],[B('G55'),10,'P'],['Cebolinha',3,'P']]],
['cam_frig','Camarão na frigideira','quentes','E',6,None,[['Camarão',200,'F'],[B('G28'),40,'F'],['Pão achatado',1,'P']]],
['lula_dore','Lula à dorê','quentes','E',10,None,[['Lula',150,'F'],['Farinha de trigo',20,'P'],['Ovo',0.5,'P'],[B('G11'),30,'P'],['Limão',10,'P']]],
['sliders','Trio de fish sliders','quentes','E',8,48,[[B('G31'),3,'F'],['Pão de cebolinha',3,'F'],[B('G07'),30,'P'],[B('G06'),20,'P'],['Cebola roxa',10,'P'],['Hortelã',2,'P'],['Pimenta dedo-de-moça',1,'P'],[B('G53'),5,'P']]],
['mexilhao','Mexilhão na panelinha','quentes','E',5,58,[['Mexilhão',500,'F'],['Vinho branco',50,'P'],['Manteiga',20,'P'],['Alho',5,'P'],['Salsa',3,'P'],['Pão achatado',1,'P']]],
['s_polvo','Sanduíche de polvo','quentes','E',6,56,[['Pão preto',1,'F'],[B('G27'),120,'F'],[B('G06'),25,'P'],['Tomate',40,'P'],['Rúcula',10,'P'],[B('G26'),10,'P']]],
['pele','Pele crocante','quentes','E',6,22,[[B('G56'),50,'P'],[B('G04'),1,'P'],['Limão',10,'P']],'Massa estufada no rescaldo, sem fritadeira (06/12)'],
['cesta','Cestinha de crocantes do mar','quentes','E',6,None,[[B('G57'),15,'P'],[B('G58'),15,'P'],[B('G59'),15,'P']],'Ideia do Fran, 06/12 · preço a definir'],
['croqueta','Croqueta de peixe','quentes','E',8,38,[[B('G30'),120,'F'],['Panko',20,'P'],['Ovo',0.3,'P'],[B('G06'),20,'P']]],
['peixe_p','Peixe na brasa P','principais','G',8,84,[['Peixe inteiro (brasa)',450,'P'],['Limão',15,'P'],['Azeite',10,'P']],'Peso do peixe inteiro'],
['peixe_m','Peixe na brasa M','principais','G',10,148,[['Peixe inteiro (brasa)',800,'P'],['Limão',20,'P'],['Azeite',15,'P']],'Peso do peixe inteiro'],
['peixe_g','Peixe na brasa G','principais','G',4,210,[['Peixe inteiro (brasa)',1300,'P'],['Limão',30,'P'],['Azeite',20,'P']],'Peso do peixe inteiro'],
['polvo','Polvo grelhado para dividir','principais','G',6,158,[[B('G27'),400,'F'],[B('G01'),15,'P'],[B('G15'),40,'P']]],
['ancho','Ancho na brasa','principais','G',5,138,[['Ancho',260,'F'],[B('G47'),20,'P']]],
['vongole','Espaguete alle vongole','principais','E',5,128,[['Vôngole',250,'F'],['Espaguete',120,'F'],['Alho',8,'P'],['Vinho branco',40,'P'],['Azeite',20,'P'],['Salsa',3,'P']]],
['caldeirada','Caldeirada na panela de barro','principais','E',3,230,[['Peixe da caldeirada',400,'F'],['Tomate',80,'P'],['Açafrão',0.1,'P'],['Vinho branco',40,'P'],['Caldo de peixe',300,'P'],['Pão achatado',1,'P']]],
['nicoise','Salada niçoise','horta','GM',5,58,[['Carapau ou anchova',80,'F'],['Ovo',1,'P'],['Azeitona preta',15,'P'],['Folhas',60,'P'],['Batata',60,'P'],[B('G46'),25,'P']]],
['brocolis','Brócolis grelhado com batatas','horta','G',4,40,[['Brócolis',200,'F'],['Batata',150,'F'],[B('G15'),30,'P']]],
['palmito','Palmito pupunha','horta','G',4,46,[['Palmito pupunha',250,'F'],[B('G47'),15,'P'],['Limão',10,'P']]],
['verde','Salada verde','horta','GM',6,36,[['Alface',30,'F'],['Rúcula',25,'F'],['Agrião',25,'F'],[B('G46'),20,'P']]],
['g_pure_b','Purê de banana-da-terra','guarnicoes','E',12,34,[[B('G17'),200,'F']]],
['g_averde','Arroz verde','guarnicoes','E',10,36,[[B('G21'),180,'F'],[B('G13'),100,'F'],['Caldo de peixe',100,'F'],['Manteiga',20,'F'],[B('G16'),20,'F'],['Cebolinha',5,'F']]],
['g_alar','Arroz laranja','guarnicoes','E',10,36,[[B('G21'),180,'F'],[B('G14'),100,'F'],['Caldo de peixe',100,'F'],[B('G15'),80,'F']]],
['g_farofa','Farofa de cebola e dendê','guarnicoes','E',10,24,[[B('G19'),80,'F']]],
['g_batata','Batata frita','guarnicoes','E',15,34,[['Batata',250,'P'],['Óleo de fritura',15,'P']]],
['g_abranco','Arroz branco','guarnicoes','E',6,26,[[B('G20'),180,'F']]],
['g_pure_bat','Purê de batata','guarnicoes','E',5,32,[[B('G18'),200,'F']]],
['g_legumes','Legumes grelhados','guarnicoes','G',6,38,[['Legumes da estação',200,'F']]],
['pudim','Pudim de leite queimado','doces','C',8,34,[['Pudim (porção)',1,'F']]],
['sorbet','Sorbet de limão siciliano','doces','C',4,30,[['Sorbet (porção, comprado)',1,'F']]],
['namelaka','Namelaka de chocolate','doces','C',5,38,[[B('G33'),1,'F'],[B('G34'),1,'F'],[B('G35'),10,'P']]],
['banana','Banana-da-terra na brasa','doces','G',4,32,[['Banana-da-terra',300,'P'],['Queijo coalho',60,'P'],['Melaço',15,'P']]],
['merengue','Merengue de verão','doces','C',5,None,[[B('G37'),1,'F'],[B('G38'),30,'P'],[B('G39'),20,'P']]],
['ilha','Ilha flutuante','doces','C',5,None,[[B('G41'),1,'F'],[B('G40'),1,'F']]],
]
# executivo de R$ 100 (03/12). Opções da carta; gramagens: proposta.
EX=[
['x_croq','Entrada · croquete de peixe',40,[[B('G30'),60,'P'],['Panko',10,'P'],['Ovo',0.2,'P']]],
['x_cev','Entrada · mini ceviche com chips',30,[['Peixe do dia (lombo, cru)',60,'P'],[B('G52'),25,'P'],[B('G22'),15,'P'],['Cebola roxa',8,'P']]],
['x_tar','Entrada · mini tártar de atum com torrada',30,[['Atum',50,'P'],[B('G10'),10,'P'],['Torrada de focaccia',2,'P']]],
['x_frango','Principal · frango, salada, arroz verde, batatas',25,[['Frango (sobrecoxa)',180,'P'],['Folhas',40,'P'],[B('G21'),120,'P'],[B('G13'),50,'P'],['Batata',150,'P']]],
['x_ancho','Principal · meio ancho, arroz, salada, purê',20,[['Ancho',130,'P'],[B('G20'),120,'P'],['Folhas',40,'P'],[B('G18'),120,'P']]],
['x_tataki','Principal · tataki de atum, feijão-verde, purê de banana',20,[['Atum',120,'P'],['Feijão-verde',40,'P'],['Cebola roxa',10,'P'],[B('G17'),120,'P']]],
['x_arroz','Principal · arroz do mar',20,[[B('G21'),150,'P'],['Camarão',40,'P'],['Lula',30,'P'],[B('G27'),20,'P'],['Creme de pimentões',50,'P'],['Bisque de camarão',80,'P']]],
['x_rig','Principal · rigatoni com fonduta e cogumelos',15,[['Rigatoni',100,'P'],['Cogumelo paris',100,'P'],['Fonduta de queijo',80,'P']]],
['x_ilha','Sobremesa · ilha flutuante',30,[[B('G41'),1,'P'],[B('G40'),1,'P']]],
['x_pudim','Sobremesa · mini pudim',30,[['Pudim (porção)',0.5,'P']]],
['x_cookie','Sobremesa · cookie de frutas vermelhas',20,[['Cookie de frutas vermelhas',1,'P']]],
['x_fruta','Sobremesa · fruta do dia',20,[['Fruta do dia',120,'P']]],
]
for p in PR:
    for c in p[6]: assert c[0] in INS,('falta INS',c[0])
for p in EX:
    for c in p[3]: assert c[0] in INS,('falta INS',c[0])
for b in LOTE.values():
    for c in b['i']: assert c[0] in INS,('falta INS lote',c[0])
APROV={'Peixe do dia (lombo, cru)':.4,'Peixe inteiro (brasa)':.9,'Peixe dos sliders':.45,'Peixe do executivo':.45,'Peixe da caldeirada':.45,'Carapau ou anchova':.45,'Atum':.85,'Lula':.8,'Camarão':.6,'Camarão grande':.6,
'Cebola':.9,'Cebola roxa':.9,'Alho':.85,'Tomate':.95,'Ciboulette':.7,'Cebolinha':.7,'Coentro':.7,'Hortelã':.6,'Salsa':.7,'Manjericão':.6,'Rúcula':.85,'Alface':.75,'Agrião':.7,'Folhas':.85,'Funcho':.7,'Pepino':.9,'Brócolis':.6,'Batata':.85,'Banana-da-terra':.7,'Abacate':.65,'Cogumelo eryngii':.95,'Cogumelo paris':.95,'Legumes da estação':.85,'Gengibre':.85,'Pimenta de cheiro':.9,'Manga':1,'Frango (sobrecoxa)':.75,'Fruta do dia':.7}
PRECO={'Camarão grande':115,'Camarão':85,'Lula':100,'Polvo cru':75,'Mexilhão':40,'Vôngole':40,'Atum':69,'Carapau ou anchova':35,
'Peixe do dia (lombo, cru)':58,'Peixe inteiro (brasa)':58,'Peixe dos sliders':58,'Peixe do executivo':58,'Peixe da caldeirada':58,
'Colar de salmão':0,'Aparas de peixe (da limpeza)':0,'Cascas e cabeças de camarão':0,'Hondashi':0,
'Cebola':6.75,'Batata':4.42,'Alho':18.2,'Pepino':1.29,'Tomate':13.69,'Limão':6.71}
NOTA={'Colar de salmão':'descarte do salmão, custo zero','Aparas de peixe (da limpeza)':'sai da limpeza do peixe do dia, não se compra','Cascas e cabeças de camarão':'sai da limpeza do camarão','Hondashi':'estoque parado: usar antes de comprar'}
PAO_MAX={'Pão de cebolinha':300,'Pão preto':120,'Pão de leite':80,'Pão achatado':50}
SEC={'gelo':'No gelo','espetos':'Primeiro na brasa','quentes':'Quentes e balcão','principais':'Da brasa e da panela','horta':'Da horta','guarnicoes':'Para acompanhar','doces':'Doces'}
js=lambda x:json.dumps(x,ensure_ascii=False)
data=f"""// Fisga · pedidos, produção e compras da semana · {VERSAO}/2026
// Gerado por tools/compras_gerar.py a partir do cardápio de 06/12 e do livro de receitas (livro_receitas.json).
// Origem: F = carta/ficha da casa · P = proposta de partida (pesar e validar) · U = Fran.
var CAT={{pescado:'Pescado',frutos:'Frutos do mar',carnes:'Carnes',horti:'Hortifrúti',lat:'Laticínios e ovos',seco:'Seco e mercearia',pao:'Padaria',conf:'Confeitaria',casa:'Feito na casa'}};
var INS={js(INS)};
var BPRACA={js(BPRACA)};
var PRACA={{G:'Grelha',GM:'Garde-manger',E:'Entremetier',C:'Confeitaria'}};
var LOTE={js(LOTE)};
var APROV={js(APROV)};
var PRECO={js(PRECO)};
var NOTA={js(NOTA)};
var PAO_MAX={js(PAO_MAX)};
var PR={js(PR)};
var EX={js(EX)};
var SEC={js(SEC)};
"""
h=open('tools/compras_modelo.html').read()
a=h.index('// Fisga · modelo de demanda');b=h.index('// cortesia:')
h=h[:a]+data+h[b:]
# lotes em cascata (base dentro de base)
old=h[h.index(' // explode lotes conhecidos'):h.index(' // compras = necessidade')]
new=''' // explode lotes em cascata (base dentro de base: alioli de sumac → alioli básico)
 var lotes={},feito={};
 for(var pass=0;pass<8;pass++){var mud=false;Object.keys(LOTE).forEach(function(b){var d=(need[b]||0)-(feito[b]||0);if(d<=1e-9)return;feito[b]=need[b];mud=true;var r=S.rend[b]!=null&&S.rend[b]!==''?+S.rend[b]:LOTE[b].r;var nl=d*B/r;if(!lotes[b])lotes[b]={r:r,n:0};lotes[b].n+=nl;LOTE[b].i.forEach(function(x){soma(x[0],nl*x[1]/B)})});if(!mud)break}
'''
h=h.replace(old,new)
h=h.replace("var KEY='fisga_semana_v1'","var KEY='fisga_compras_v3'")
h=h.replace('Produção da semana · v2 · 05/12','Pedidos e produção · '+VERSAO)
h=h.replace('<title>Fisga · Produção da semana</title>','<title>Fisga · Pedidos e produção</title>')
h=h.replace("['g_sbat'","['x_none'") 
# lista de produção: bases de livro com id
h=h.replace("info+=(info?' · ':'')+f1(lo.n)+' lotes de '+qtd(x.n,lo.r)","info+=(info?' · ':'')+f1(lo.n)+' lotes de '+qtd(x.n,lo.r)+(LOTE[x.n].id?' · '+LOTE[x.n].id:'')")
# compras: nota do insumo
h=h.replace("t.appendChild(E('small',{},'líquido '+qtd(n,r.need[n])+(v!=null?' · '+R$(v):' · sem preço')));","t.appendChild(E('small',{},'líquido '+qtd(n,r.need[n])+(NOTA[n]?' · '+NOTA[n]:(v!=null?' · '+R$(v):' · sem preço'))));")
h=h.replace("Bases sem receita escrita ainda não entram aqui (só as que têm lote).","Bases do livro de receitas entram pelo lote; as que ainda não têm quantidade no livro aparecem só na Produção.")
h=h.replace("Mix de partida: proposta de 26/11 sobre a carta de 21/11, sem venda real.","Mix de partida: proposta sobre a carta de 06/12, sem venda real. Pele e cestinha: 6 a cada 100 pax, proposta.")
h=h.replace("Rendimento dos lotes (pesar)')","Rendimento dos lotes (pesar)');m.appendChild(E('p',{class:'pr'},'Padrão: o rendimento escrito no livro de receitas.'))")
h=h.replace("'rende, em g: padrão '","(LOTE[b].id||'')+' · rende, em '+(INS[b]?INS[b][1]:'g')+': padrão '")
h=h.replace('</div></div></header>','</div></div><a href="index.html" style="margin-left:auto;align-self:flex-start;font:600 11px/1 system-ui,sans-serif;letter-spacing:.12em;color:inherit;opacity:.7;text-decoration:none;border:1px solid currentColor;padding:6px 9px;border-radius:2px">INÍCIO</a></header>',1)
assert 'fisga_compras_v3' in h
open('compras.html','w').write(h)
print('lotes',len(LOTE),'insumos',len(INS));print('sem regra:',sorted(FALTOU))
