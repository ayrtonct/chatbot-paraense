import os

# Códigos de escape ANSI para colorir a saída no terminal
class Cores:
    """Classe para definir cores no terminal."""
    VERDE = '\033[92m'
    AMARELO = '\033[93m'
    AZUL = '\033[94m'
    CIANO = '\033[96m'
    MAGENTA = '\033[95m'
    VERMELHO = '\033[91m'
    RESET = '\033[0m'
    NEGRITO = '\033[1m'

def exibir_banner():
    """Exibe o banner ASCII inicial do chatbot."""
    banner = f"""{Cores.VERDE}{Cores.NEGRITO}
  ____  _           _   _           _      ____                                       
 / ___|| |__   __ _| |_| |__   ___ | |_   |  _ \ __ _ _ __ __ _  ___ _ __  ___  ___ 
| |    | '_ \ / _` | __| '_ \ / _ \| __|  | |_) / _` | '__/ _` |/ _ \ '_ \/ __|/ _ \\
| |___ | | | | (_| | |_| |_) | (_) | |_   |  __/ (_| | | | (_| |  __/ | | \__ \  __/
 \____||_| |_|\__,_|\__|_.__/ \___/ \__|  |_|   \__,_|_|  \__,_|\___|_| |_|___/\___|
                                                                                    
    Assistente Turístico e Cultural do Pará - Égua, maninho, seja bem-vindo!
{Cores.RESET}
    Digite {Cores.VERMELHO}'sair'{Cores.RESET} a qualquer momento para encerrar a conversa.
    =============================================================================
    """
    print(banner)

def limpar_tela():
    """Limpa a tela do terminal dependendo do sistema operacional."""
    os.system('cls' if os.name == 'nt' else 'clear')
