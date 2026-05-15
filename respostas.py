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
        "Rapaz, o Pará tem lugar que não acaba mais! Tu tens que conhecer a Estação das Docas, o Ver-o-Peso, o Mangal das Garças e dar um pulo em Alter do Chão se der tempo. Égua do lugar lindo!",
        "Olha, se tu queres passear, não pode deixar de ir na Ilha do Combu tomar um açaí de frente pro rio, e visitar o Theatro da Paz no centro.",
        "Turismo aqui é forte! Temos as praias de Salinas para quem gosta de mar agitado, e as praias de rio em Mosqueiro e Outeiro bem pertinho da capital."
    ],
    
    "comida_tipica": [
        "Eita, falou de comida é comigo mesmo! Aqui a gente tem o Tacacá pra tomar no fim da tarde, o Vatapá paraense, a Maniçoba que demora 7 dias pra cozinhar, e claro, o nosso Açaí puro com peixe frito. Tu é doido, é bom demais!",
        "Se tu vires aqui, tem que comer um filhote com jambu e tucupi. E não esquece da unha de caranguejo! É comida pai d'égua pra ninguém botar defeito.",
        "Nossa culinária é a melhor do Brasil, sem puxar sardinha. Pede um açaí grosso com charque frito ou um tacacá bem quente pra tu veres a mágica acontecer."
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
