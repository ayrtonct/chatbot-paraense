import re
from base_conhecimento import EXPRESSOES
from respostas import obter_resposta
from fallback import obter_resposta_fallback

# Padrões Regex para identificar intenções gerais
PADROES_INTENCOES = {
    "costumes": r"\b(costume|costumes|habito|habitos|tradicao|tradicoes|cultura|cultural|culturais)\b",
    "saudacao": r"\b(oi|ola|e ai|fala|tudo bem|bom dia|boa tarde|boa noite|opa)\b",
    "despedida": r"\b(tchau|falou|ate mais|ate logo|fui|vou indo)\b",
    "fome": r"\b(fome|comer|brocado|brocada)\b",
    "comida_pato_tucupi": r"\b(pato no tucupi|pato tucupi|pato)\b",
    "comida_tacaca": r"\b(tacaca|tacacazeira|tacacazeiras|cuia)\b",
    "comida_manicoba": r"\b(manicoba|feijoada paraense)\b",
    "comida_cupuacu": r"\b(cupuacu|doce de cupuacu)\b",
    "comida_tipica": r"\b(tacaca|acai|vatapa|manicoba|tucupi|jambu|peixe frito|comida|comidas|tipica|tipicas|prato|pratos|culinaria)\b",
    "turismo_marajo": r"\b(marajo|ilha do marajo|bufalo|bufalos|ceramica marajoara|fluviomaritima)\b",
    "turismo_alter_do_chao": r"\b(alter do chao|alter|tapajós|tapajos|santarem|caribe amazonico)\b",
    "turismo_caxiuana": r"\b(caxiuana|flona|floresta nacional de caxiuana|ferreira penna)\b",
    "turismo_cirio": r"\b(cirio|cirio de nazare|nazare|procissao|nossa senhora de nazare)\b",
    "turismo_ver_o_peso": r"\b(ver o peso|ver-o-peso|mercado de ferro|baia do guajara|guajara)\b",
    "turismo": r"\b(turista|turistas|turistico|turistica|visitar|conhecer|turismo|passear|lugar|lugares|praia|museu|estacao das docas|ver o peso|ponto turistico|pontos turisticos)\b",
    "clima": r"\b(clima|tempo|quente|calor|sol|chuva|chovendo|toro)\b",
    "agradecimento": r"\b(obrigado|obrigada|valeu|agradecido)\b"
}

# Padrões Regex para identificar solicitações de explicação
PADROES_EXPLICACAO = r"\b(o que e|o que significa|o que quer dizer|significado de|oque e|q q e|qq e|q que e|explica)\b"

def identificar_intencao_e_responder(texto_processado):
    """
    Motor de regras do chatbot.
    Recebe o texto pré-processado e determina a resposta com base em prioridades.
    """
    
    # PRIORIDADE 1: Solicitação de explicação de expressão regional
    # Ex: "o que significa égua", "o que é reimoso"
    if re.search(PADROES_EXPLICACAO, texto_processado):
        for chave, dados in EXPRESSOES.items():
            # Verifica se alguma variação da palavra está no texto
            for variacao in dados['variacoes']:
                # Padronizamos a busca da variação no texto (a variação já deve estar tratada)
                if re.search(r"\b" + re.escape(variacao) + r"\b", texto_processado):
                    resposta = (
                        f"Ah, tu queres saber sobre '{dados['termo']}'? "
                        f"Significa: {dados['significado']} "
                        f"A gente usa assim: '{dados['contexto']}'"
                    )
                    return resposta
                    
    # PRIORIDADE 2: Menção direta a uma expressão regional no meio da conversa
    # O chatbot identifica e comenta sobre o uso da expressão.
    for chave, dados in EXPRESSOES.items():
        for variacao in dados['variacoes']:
            if re.search(r"\b" + re.escape(variacao) + r"\b", texto_processado):
                # Se a pessoa só usou a expressão (ex: "éguah", "tô brocado")
                if chave == "brocado":
                    return obter_resposta("fome")
                elif chave == "cuira":
                    return "Tá com cuíra, é? Vai dar uma volta na praça pra acalmar os nervos!"
                elif chave == "reimoso":
                    return "Égua, muito cuidado com comida remosa, especialmente se tu tens alguma ferida ou alergia, melhor evitar o porco e caranguejo."
                elif chave == "egua" or chave == "pai degua":
                    # Resposta genérica confirmando o sentimento
                    return "Égua, né? Nós paraenses usamos isso pra tudo, é a nossa vírgula sonora!"
                elif chave == "leso" or chave == "abestado":
                    return "Quem é o leso da história? Aqui a gente fala brincando, mas às vezes a pessoa dá mancada mesmo."
                # Resposta padrão para identificação de expressão regional
                return f"Tu usaste a expressão '{dados['termo']}'! Nós paraenses adoramos usar isso."

    # PRIORIDADE 3: Intenções Gerais de Conversa
    for intencao, padrao in PADROES_INTENCOES.items():
        if re.search(padrao, texto_processado):
            # Obter uma resposta da lista baseada na intenção
            resposta = obter_resposta(intencao)
            if resposta:
                return resposta

    # PRIORIDADE 4: Fallback (Nenhuma intenção ou palavra-chave identificada)
    return obter_resposta_fallback()
