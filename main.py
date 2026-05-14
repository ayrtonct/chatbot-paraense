import sys
from utils import exibir_banner, limpar_tela, Cores
from preprocessamento import normalizar_texto
from regras import identificar_intencao_e_responder
from logs import registrar_log

def main():
    limpar_tela()
    exibir_banner()
    
    print(f"{Cores.AZUL}Chatbot:{Cores.RESET} E aí, maninho! Sou o teu Assistente Turístico e Cultural do Pará.")
    print(f"{Cores.AZUL}Chatbot:{Cores.RESET} Podes me perguntar sobre comida, lugares pra visitar, nosso clima, ou o que significa alguma palavra daqui.")
    print("-" * 75)
    
    while True:
        try:
            # Captura a entrada do usuário
            entrada_usuario = input(f"{Cores.VERDE}Você:{Cores.RESET} ")
            
            # Condição de saída
            if entrada_usuario.strip().lower() == 'sair':
                mensagem_despedida = "Falou, maninho! Volte sempre e não esquece de tomar teu açaí."
                print(f"{Cores.AZUL}Chatbot:{Cores.RESET} {mensagem_despedida}")
                registrar_log(entrada_usuario, mensagem_despedida)
                break
                
            # Evita entrada vazia
            if not entrada_usuario.strip():
                continue
                
            # 1. Pré-processamento
            texto_processado = normalizar_texto(entrada_usuario)
            
            # 2. Identificação de Intenção e Resposta
            resposta = identificar_intencao_e_responder(texto_processado)
            
            # 3. Exibição da resposta
            print(f"{Cores.AZUL}Chatbot:{Cores.RESET} {resposta}")
            
            # 4. Registrar log
            registrar_log(entrada_usuario, resposta)
            
        except KeyboardInterrupt:
            # Lidar com Ctrl+C graciosamente
            print(f"\n{Cores.AZUL}Chatbot:{Cores.RESET} Fui de base! Falou, maninho.")
            sys.exit(0)
        except Exception as e:
            # Fallback de erro do sistema
            print(f"{Cores.VERMELHO}Ocorreu um erro inesperado: {e}{Cores.RESET}")

if __name__ == "__main__":
    main()
