# Chatbot Regional Paraense 🌴🥥

Um chatbot baseado em regras focado na cultura, turismo e linguajar do estado do Pará. O projeto atua como um "Assistente Turístico e Cultural Paraense", capaz de conversar informalmente, explicar expressões locais e dar dicas de culinária e turismo. 

> O chatbot foi desenvolvido respeitando a cultura local, de forma educativa e sem o uso de caricaturas ou estereótipos pejorativos.

## Arquitetura e Funcionamento

Este sistema é estritamente **baseado em regras**, construído apenas com Python nativo, sem utilização de modelos generativos (LLMs), machine learning ou bibliotecas complexas de NLP.

### Módulos do Sistema:
- `main.py`: Entrypoint da aplicação, gerencia a interface gráfica (via terminal com cores ANSI), captura os inputs do usuário e orquestra o fluxo de dados (loop principal).
- `preprocessamento.py`: Realiza a normalização textual do input do usuário. Remove acentuações usando a biblioteca `unicodedata`, converte para minúsculas, e remove pontuações excessivas com Expressões Regulares (`regex`), mitigando variações ortográficas simples.
- `regras.py`: O "cérebro" do chatbot. Implementa um motor de regras com múltiplas condicionais e busca de padrões regex (priorizando intenções de forma estruturada).
- `base_conhecimento.py`: Repositório de dados em formato de dicionário (JSON-like) contendo +15 expressões regionais, com significado, contexto de uso e variações.
- `respostas.py`: Contém arrays de múltiplas respostas estáticas categorizadas por intenção, que são escolhidas de forma pseudoaleatória usando a biblioteca nativa `random`.
- `fallback.py`: Módulo responsável por devolver respostas padronizadas quando as regras falham em detectar uma intenção reconhecível.
- `logs.py`: Utilitário que grava todas as interações (data, input e output) em um arquivo `.txt`.
- `utils.py`: Funções auxiliares, como banner ASCII e cores para o terminal.

### Motor de Regras e Lógica
O motor de regras funciona em uma **ordem de prioridade estrita**:
1. **Prioridade 1 (Explicações):** Verifica se o usuário explicitamente pediu o significado de algo (ex: *"o que significa"*, *"o que é"*). Se sim, varre a base de conhecimento pela palavra adjacente e retorna o significado oficial.
2. **Prioridade 2 (Uso Contextual):** Caso não seja uma pergunta de significado, o bot checa se o usuário utilizou gírias e expressões regionais na frase (ex: *"tô brocado"*). Ele então extrai a expressão e responde de acordo com a semântica da palavra.
3. **Prioridade 3 (Intenções Gerais):** Se nenhuma expressão foi detectada, procura por intenções mais amplas como saudações, turismo, clima ou comida típica.
4. **Prioridade 4 (Fallback):** Se o texto não casar com nenhum regex programado, uma resposta genérica (mas regionalizada) de incompreensão é disparada.

---

> [!WARNING]
> ## Falhas, Ambiguidades e Decisões de Projeto
>
> Por se tratar de um modelo de regras estáticas (e não uma IA Semântica/Generativa), este chatbot apresenta certas limitações intrínsecas:
> 
> *   **Ausência de Memória/Contexto:** O bot avalia frase por frase isoladamente. Se o usuário disser "o que é tacacá?" e depois perguntar "como eu faço para chegar lá?", o bot não saberá que "lá" se refere ao local onde se come tacacá.
> *   **Dependência Estrita de Palavras-chave:** O bot busca por sequências de caracteres literais via expressões regulares. Se o usuário falar "estou necessitando ingerir alimentos" em vez de "tô com fome" ou "tô brocado", o sistema possivelmente acionará o *fallback*.
> *   **Problemas com Ironia e Sarcasmo:** Uma frase como "que clima maravilhosamente frio" falada num dia de sol forte em Belém (40ºC) não será compreendida pelo bot como ironia. Ele detectará a palavra "clima" e "frio" e pode dar uma resposta conflitante.
> *   **Conflito de Regras (Ambiguidade):** Frases que contêm múltiplas palavras-chave de diferentes intenções podem causar respostas inesperadas, prevalecendo a intenção que tiver maior hierarquia na condicional `if/else` estruturada.
> 
> **Exemplo de falha clássica em sistemas de regras:**
> *Usuário:* "Eu odeio tacacá"
> *Bot:* "Eita, falou de comida é comigo mesmo! Aqui a gente tem o Tacacá pra tomar no fim da tarde... É comida pai d'égua!"
> *(O bot não entende a negação 'odeio', apenas encontra a keyword 'tacacá')*

## Como Executar

1. Certifique-se de ter o Python (3.x) instalado na sua máquina.
2. Navegue até o diretório do projeto:
   ```bash
   cd chatbot_paraense
   ```
3. Execute o arquivo principal:
   ```bash
   python main.py
   ```
4. Para visualizar o histórico das conversas geradas no sistema de arquivos, abra `historico_conversas.txt`.
