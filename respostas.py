import random

# Respostas para diferentes intenções
RESPOSTAS = {
    "saudacao": [
        "E aí, maninho! Tudo tranquilo por aí?",
        "Fala, pai d'égua! Em que posso te ajudar hoje?",
        "Opa, seja muito bem-vindo! Tá precisando de alguma dica daqui da nossa terra?",
        "Eeeegua, quem é vivo sempre aparece! Fala aí, o que tu mandas?"
    ],
    
    "despedida": [
        "Falou, maninho! Vai pela sombra que o sol tá de rachar a moleira.",
        "Até mais! Qualquer hora dá uma passada pra tomar um açaí.",
        "Tchau! Fica com Deus e simbora que ainda tem muita coisa pra fazer.",
        "Té logo! Cuidado com o reimoso, hein?"
    ],
    
    "turismo": [
        "Rapaz, o Pará tem lugar que não acaba mais! Tem a Ilha do Marajó com seus búfalos, o Ver-o-Peso no coração de Belém, o Alter do Chão que é o Caribe Amazônico, a FLONA de Caxiuanã pra quem ama natureza, e o Círio de Nazaré que para tudo em outubro. Égua do lugar lindo!",
        "Olha, se tu queres passear, não pode deixar de ir no Ver-o-Peso, dar uma volta pela Ilha do Marajó, e se der, corre pra Alter do Chão que é de tirar o fôlego. E em outubro, o Círio de Nazaré é imperdível!",
        "Turismo aqui é forte! Temos a maior ilha fluviomarítima do mundo (Marajó), o maior mercado a céu aberto da América Latina (Ver-o-Peso), praias de rio em Alter do Chão, e a maior procissão religiosa do mundo no Círio de Nazaré."
    ],

    "turismo_marajo": [
        "A Ilha do Marajó é de outro mundo, maninho! É a maior ilha fluviomarítima do mundo, fica na foz do Rio Amazonas. Tem búfalos soltos pelas ruas, praias de água doce e a cerâmica marajoara, que é uma das mais sofisticadas do país. Vale muito se hospedar numa das fazendas históricas de lá!",
        "Égua, a Ilha do Marajó é impressionante! Búfalo andando livre, artesanato de cerâmica que é patrimônio cultural, praias de água doce e uma tranquilidade que não se acha em lugar nenhum. Uma experiência completamente diferente de qualquer outro destino brasileiro.",
        "A Ilha do Marajó é destino obrigatório! Maior ilha fluviomarítima do planeta, é famosa pelos búfalos, pela cerâmica marajoara e pelo contato com a natureza amazônica pura. Se vai lá, não deixa de passear pelas fazendas históricas da região."
    ],

    "turismo_alter_do_chao": [
        "Alter do Chão é o Caribe Amazônico, mano! Uma vila encantadora às margens do Rio Tapajós, em Santarém. De setembro a novembro, quando a seca vem, surgem praias de areia branca e água cristalina que parece mentira. Tem mergulho, caiaque e passeios pela floresta. É de outro nível!",
        "Égua, Alter do Chão é destino pra contar história! A água do Tapajós é tão limpa e azulzinha que parece Caribe. No período da seca aparecem praias paradisíacas que enchem o olho. Vai lá de setembro a novembro pra aproveitar melhor.",
        "Alter do Chão, em Santarém, é o tesouro escondido do Pará. Praia de areia branca com água cristalina no meio da Amazônia — parece impossível, mas existe! O melhor período é entre setembro e novembro. Ideal pra mergulho, caiaque e passeio de barco pela floresta."
    ],

    "turismo_caxiuana": [
        "A FLONA de Caxiuanã é um dos destinos mais preservados da Amazônia, maninho! Lá funciona a Estação Científica Ferreira Penna, que faz pesquisas sobre o ecossistema amazônico. Tem trilhas na floresta, avistamento de pássaros e passeios de barco nos igarapés. É natureza bruta de verdade!",
        "Égua, Caxiuanã é pra quem quer natureza de verdade! A Floresta Nacional tem uma biodiversidade que impressiona qualquer um. Animais, pássaros, igarapés, trilhas... e tudo muito preservado. A Estação Científica Ferreira Penna é referência de pesquisa na Amazônia.",
        "A Floresta Nacional de Caxiuanã é um paraíso selvagem! Biodiversidade impressionante, trilhas na mata fechada, passeios de barco pelos igarapés e a chance de ver fauna e flora amazônica pura. Um destino de aventura e ciência ao mesmo tempo!"
    ],

    "turismo_cirio": [
        "O Círio de Nazaré é a maior procissão religiosa do mundo, mano! Todo segundo domingo de outubro, mais de dois milhões de fiéis tomam as ruas de Belém acompanhando a imagem de Nossa Senhora de Nazaré. É emoção, fé, culinária típica e uma energia cultural que enche o coração!",
        "Égua, o Círio de Nazaré para o Pará todo! É em outubro, em Belém, e reúne mais de dois milhões de pessoas nas ruas. Além da procissão sagrada, tem festas, comida típica e aquela energia que só quem viveu sabe explicar. É a alma paraense em forma de festa!",
        "O Círio de Nazaré é imperdível, maninho! A maior procissão religiosa do planeta acontece em Belém todo segundo domingo de outubro. Dois milhões de fiéis, fé, culinária típica e uma celebração cultural única. Quem vai uma vez, quer voltar sempre!"
    ],

    "turismo_ver_o_peso": [
        "O Ver-o-Peso é o coração de Belém, mano! É o maior mercado a céu aberto da América Latina. Lá tu encontras ervas medicinais amazônicas, peixes exóticos, açaí fresquíssimo e especiarias únicas da floresta. Ainda tem o Mercado de Ferro e uma vista linda da Baía do Guajará, especialmente no amanhecer. É de parar!",
        "Égua, o Ver-o-Peso é destino obrigatório! O maior mercado a céu aberto das Américas fica bem no centro de Belém, na beira da Baía do Guajará. Tem tudo: peixes da Amazônia, ervas, açaí, artesanato... e a vista de manhã cedo é de tirar o fôlego. Vai cedo pra aproveitar!",
        "O Ver-o-Peso pulsa de vida! Maior mercado a céu aberto da América Latina, é onde tu sentes a alma de Belém. Produtos da floresta, peixes exóticos, ervas medicinais, e a famosa vista da Baía do Guajará ao amanhecer. O complexo ainda inclui o belo Mercado de Ferro."
    ],
    
    "comida_tipica": [
        "Eita, falou de comida é comigo mesmo! Aqui a gente tem o Pato no Tucupi, o Tacacá nas cuias das tacacazeiras, a Maniçoba que é a feijoada paraense, o Açaí puro com peixe frito e o Doce de Cupuaçu de sobremesa. É comida pai d'égua do começo ao fim!",
        "Se tu vires aqui, tu tens que comer um pato no tucupi com jambu, tomar um tacacá bem quente na cuia e fechar com um doce de cupuaçu. Nossa culinária é a melhor do Brasil, sem puxar sardinha!",
        "Nossa culinária é de outro nível! Tacacá, Maniçoba, Pato no Tucupi, Açaí grosso com peixe frito e Doce de Cupuaçu — cada prato tem história, ingrediente da floresta e sabor que não tem igual no mundo."
    ],

    "comida_pato_tucupi": [
        "Égua, o Pato no Tucupi é o rei da mesa paraense! O pato é cozido e servido mergulhado no tucupi — aquele caldo amarelo da mandioca brava fermentada — com jambu que deixa a língua dormente. É presença obrigatória no Círio de Nazaré e o prato mais emblemático do Pará!",
        "Fala sério, pato no tucupi é uma experiência que tu não esquece! O tucupi é amarelo, azedo, gostoso demais. O jambu dá aquela dormência na língua que é a graça da coisa. É o símbolo máximo da gastronomia paraense, maninho!",
        "O Pato no Tucupi é nosso prato principal, sem discussão! Pato cozido, mergulhado em tucupi quente, com jambu deixando a boca formigando. Quem prova uma vez não esquece mais. Na mesa do Círio então, é sagrado!"
    ],

    "comida_tacaca": [
        "O Tacacá é ícone da cultura paraense, mano! É servido quente em cuias pelas tacacazeiras nas ruas de Belém. Leva tucupi, goma de tapioca, camarão seco e jambu. O caldo quente mais a dormência do jambu criam uma experiência que não tem em lugar nenhum do mundo!",
        "Égua, tacacá é vida! Aquele caldinho quente servido na cuia, com camarão, jambu e tucupi. A gente toma no fim da tarde nas feiras e nas ruas. A dormência do jambu na boca é a sensação mais paraense que existe!",
        "O Tacacá é um dos caldos mais icônicos do Norte do Brasil. Cuia na mão, tucupi fervendo, camarão seco e jambu que entorpece a língua. É uma experiência gastronômica impossível de esquecer — e vicia!"
    ],

    "comida_manicoba": [
        "A Maniçoba é a feijoada paraense, mas ainda mais trabalhosa! As folhas de mandioca brava ficam cozinhando vários dias até perder a toxicidade, aí misturam com carnes defumadas, toucinho e linguiça. O resultado é um prato escuro, encorpado e cheio de sabor. É coisa de festa, maninho!",
        "Égua, maniçoba é prato de respeito! Folha de mandioca brava cozida por dias para perder o veneno, depois mistura com carnes e embutidos defumados. Fica um caldo escuro e gostoso que faz qualquer um comer dois pratos. É a feijoada da Amazônia!",
        "A Maniçoba dá trabalho, mas vale cada dia de espera! São vários dias cozinhando as folhas de mandioca brava pra tirar a toxina, depois junta carnes defumadas e linguiça. É muito apreciada em festas e celebrações tradicionais do Pará. Prato de raiz!"
    ],

    "comida_cupuacu": [
        "O cupuaçu é a fruta rainha da Amazônia, mano! No Pará ele vira sorvete, mousse, bombom, suco e o famoso doce cremoso com polpa e leite condensado. O sabor é único — mistura de chocolate com fruta tropical. É a sobremesa perfeita pra fechar qualquer refeição paraense!",
        "Égua, doce de cupuaçu é coisa dos deuses! A fruta é da Amazônia e tem um sabor que não tem comparação — entre o chocolate e a fruta tropical. Vira sorvete, mousse, bombom... mas o doce cremoso com leite condensado é o clássico. Tem que provar!",
        "O cupuaçu é uma das frutas mais amadas do Pará! Aqui a gente faz sorvete, suco, doce cremoso, bombom... O sabor é único, impossível de comparar. Se tu nunca provaste, tás devendo uma experiência amazônica à tua vida!"
    ],
    
    "clima": [
        "Mano, aqui a gente tem duas estações: a que chove todo dia (inverno) e a que chove e faz um calor infernal (verão). Hoje tá um sol pra cada cabeça!",
        "Tá quente que só a gota serena! Mas relaxa que no fim da tarde, por volta das 16h, sempre cai aquele toró (chuva forte) pra refrescar um pouco.",
        "O clima aqui é quente e úmido. Se tu fores sair, leva o guarda-chuva e uma garrafa de água gelada, porque o calor não perdoa."
    ],

    "costumes": [
        "Um costume bem paraense é tomar açaí com comida salgada, como peixe frito ou charque. Também é comum tomar tacacá no fim da tarde e conversar usando expressões como 'égua' e 'pai d'égua'.",
        "Aqui no Pará, muita gente gosta de ir à feira cedo, tomar um tacacá no fim da tarde e reunir a família para comer açaí com peixe. São hábitos muito ligados ao rio, à comida e à conversa.",
        "Entre os costumes paraenses estão valorizar a culinária local, usar expressões regionais no dia a dia e viver muito perto dos rios, das feiras e das festas populares, como o Círio de Nazaré."
    ],
    
    "fome": [
        "Tá brocado, é? Arreda lá no Ver-o-Peso que tem peixe frito com açaí esperando por ti!",
        "Rapaz, se a fome bateu, vai procurar uma barraca de tacacá ou pede um x-caboquinho que tu ficas novo em folha.",
        "Égua da broca! Vai comer um prato de maniçoba que tu passas o resto do dia de bubuia."
    ],
    
    "agradecimento": [
        "De nada, maninho! Tamo aqui pra isso.",
        "Que é isso, não tem de quê! Qualquer coisa prende o grito.",
        "Tranquilo, parceiro! Precisando, é só chamar."
    ]
}

def obter_resposta(intencao):
    """
    Retorna uma resposta aleatória baseada na intenção identificada.
    """
    if intencao in RESPOSTAS:
        return random.choice(RESPOSTAS[intencao])
    return None
