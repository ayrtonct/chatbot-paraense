import re
import unicodedata

def remover_acentos(texto):
    """
    Remove acentos de uma string, mantendo os caracteres base.
    """
    nfkd = unicodedata.normalize('NFKD', texto)
    return u"".join([c for c in nfkd if not unicodedata.combining(c)])

def normalizar_texto(texto):
    """
    Realiza o pré-processamento da entrada do usuário:
    1. Converte para minúsculas
    2. Remove acentos
    3. Remove pontuações e caracteres especiais
    4. Remove espaços extras
    """
    if not texto:
        return ""
        
    # 1. Minúsculas
    texto = texto.lower()
    
    # 2. Remove acentos
    texto = remover_acentos(texto)
    
    # 3. Remove pontuações (mantém apenas letras, números e espaços)
    texto = re.sub(r'[^a-z0-9\s]', '', texto)
    
    # 4. Remove espaços extras (trim e espaços múltiplos)
    texto = re.sub(r'\s+', ' ', texto).strip()
    
    return texto
