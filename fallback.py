import random

FALLBACKS = [
    "Égua, maninho, não entendi o que tu quiseste dizer. Explica melhor aí.",
    "Rapaz, essa eu não saquei não. Fala de outro jeito que talvez eu entenda.",
    "Te expressa melhor aí, parceiro. Minha cabeça tá meio lesa hoje e não peguei a tua ideia.",
    "Bateu na trave essa! Não conheço muito sobre isso, foca na nossa cultura paraense que eu respondo.",
    "Eita, acho que tu falaste grego agora. Traduz pro paraense pra mim?"
]

def obter_resposta_fallback():
    """
    Retorna uma resposta padrão quando o chatbot não entende a intenção.
    """
    return random.choice(FALLBACKS)
