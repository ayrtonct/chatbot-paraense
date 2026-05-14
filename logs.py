import datetime
import os

ARQUIVO_LOG = "historico_conversas.txt"

def registrar_log(mensagem_usuario, resposta_bot):
    """
    Salva a conversa em um arquivo .txt com data e hora.
    """
    agora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    linha_log = f"[{agora}] USER: {mensagem_usuario}\n[{agora}] BOT: {resposta_bot}\n{'-'*50}\n"
    
    # Usa append ('a') para não sobrescrever as conversas anteriores e utf-8 por causa dos acentos
    try:
        with open(ARQUIVO_LOG, "a", encoding="utf-8") as arquivo:
            arquivo.write(linha_log)
    except Exception as e:
        print(f"Erro ao salvar log: {e}")
