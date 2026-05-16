# Chatbot Regional Paraense 🌴🥥

Um chatbot baseado em regras focado na cultura, turismo e linguajar do estado do Pará. O projeto atua como um "Assistente Turístico e Cultural Paraense", capaz de conversar informalmente, explicar expressões locais e dar dicas de culinária e turismo.

Pode ser executado via **terminal** ou via **interface web** em `localhost:5000`.

> O chatbot foi desenvolvido respeitando a cultura local, de forma educativa e sem o uso de caricaturas ou estereótipos pejorativos.

---

## Cobertura de Conteúdo

### 💬 Expressões Regionais (15)
`égua` · `pai d'égua` · `maninho` · `brocado` · `pitiú` · `leso` · `te manca` · `chibata` · `cuíra` · `arreda` · `reimoso` · `abestado` · `papoco` · `bubuia` · `simbora`

### 🍽️ Comidas Típicas (5)
| Prato | Palavras-chave |
|---|---|
| Pato no Tucupi | pato, pato no tucupi |
| Tacacá | tacacá, tacacazeira, cuia |
| Maniçoba | maniçoba, feijoada paraense |
| Açaí com Peixe Frito | açaí, peixe frito |
| Doce de Cupuaçu | cupuaçu, doce de cupuaçu |

### 🗺️ Pontos Turísticos (5)
| Destino | Palavras-chave |
|---|---|
| Ilha do Marajó | marajó, búfalo, cerâmica marajoara |
| Ver-o-Peso | ver-o-peso, mercado de ferro, baía do Guajará |
| Alter do Chão | alter do chão, tapajós, Santarém, Caribe amazônico |
| FLONA de Caxiuanã | caxiuanã, flona, Ferreira Penna |
| Círio de Nazaré | círio, nazaré, procissão |

### ☀️ Outros Temas
`clima` · `costumes` · `saudação` · `despedida` · `agradecimento`

---

## Arquitetura e Funcionamento

Este sistema é estritamente **baseado em regras**, construído com Python e Flask, sem utilização de modelos generativos (LLMs), machine learning ou bibliotecas complexas de NLP.

### Módulos do Sistema

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Entrypoint do modo terminal: loop de conversa, cores ANSI, orquestra o fluxo |
| `server.py` | Servidor Flask: serve a interface web e expõe o endpoint `POST /chat` |
| `preprocessamento.py` | Normalização textual: minúsculas, remoção de acentos e pontuação via `unicodedata` e regex |
| `regras.py` | Motor de regras: aplica as 4 prioridades e decide qual resposta gerar |
| `base_conhecimento.py` | Base de dados estruturada das 15 expressões regionais (termo, significado, contexto, variações) |
| `respostas.py` | Banco de respostas pré-escritas por intenção, retornadas aleatoriamente via `random.choice()` |
| `fallback.py` | Respostas genéricas regionalizadas para entradas não reconhecidas |
| `logs.py` | Grava todas as interações em `historico_conversas.txt` com timestamp |
| `utils.py` | Banner ASCII e constantes de cores ANSI para o terminal |
| `templates/index.html` | Interface web do chat (HTML + CSS + JS puro, sem frameworks) |

### Motor de Regras e Prioridades

O motor de regras em `regras.py` avalia cada mensagem em **ordem de prioridade estrita**:

**1 — Pedido de explicação de expressão regional**
Detecta padrões como *"o que é"*, *"o que significa"*, *"explica"*. Se o texto também contém uma variação de expressão cadastrada em `base_conhecimento.py`, monta a resposta **dinamicamente** a partir dos campos `significado` e `contexto` do dicionário — sem resposta pré-escrita.

**2 — Uso direto de expressão regional**
Se o usuário empregou uma gíria ou expressão paraense na frase (ex: *"tô brocado"*), o bot reage de forma contextual — algumas expressões têm reações específicas (ex: `brocado` → resposta sobre fome), outras têm reação genérica de reconhecimento.

**3 — Intenções gerais de conversa**
Percorre o dicionário `PADROES_INTENCOES` em ordem, buscando correspondência regex. Intenções mais específicas (ex: `turismo_marajo`, `comida_tacaca`) ficam antes das genéricas (`turismo`, `comida_tipica`) para evitar que padrões amplos consumam mensagens que deveriam ter resposta detalhada. Chama `obter_resposta(intencao)` para retornar uma resposta aleatória.

**4 — Fallback**
Nenhuma regra anterior bateu: retorna uma resposta regionalizada de não entendimento via `obter_resposta_fallback()`.

### As Duas Arquiteturas de Conhecimento

O sistema usa abordagens distintas para diferentes tipos de conteúdo:

**Dados estruturados** — expressões regionais (`base_conhecimento.py`)
- Armazenadas com campos semânticos: `termo`, `significado`, `contexto`, `variacoes`
- Respostas geradas dinamicamente; adicionar uma expressão não exige escrever respostas
- Suporta detecção de variações ortográficas explícitas (`egua`, `eguah`, `eeegua`...)

**Padrões + respostas pré-escritas** — comidas e turismo (`regras.py` + `respostas.py`)
- Padrões regex detectam a intenção; respostas são listas de strings escolhidas aleatoriamente
- Permite respostas mais detalhadas e naturais, escritas livremente
- Não suporta a pergunta estruturada *"o que é X?"* — responde de forma informativa mas não explicativa

---

> [!WARNING]
> ## Falhas, Ambiguidades e Decisões de Projeto
>
> Por se tratar de um modelo de regras estáticas (e não uma IA semântica/generativa), este chatbot apresenta limitações intrínsecas:
>
> - **Ausência de memória/contexto:** O bot avalia cada frase isoladamente. Se o usuário disser "o que é tacacá?" e depois "como chego lá?", o bot não saberá que "lá" se refere ao local onde se come tacacá.
> - **Dependência estrita de palavras-chave:** Se o usuário disser "estou necessitando ingerir alimentos" em vez de "tô com fome", o sistema acionará o fallback.
> - **Colisões de padrão:** Palavras como `"pato"` (qualquer contexto), `"alter"` (do verbo alterar) e `"nazare"` (nome próprio) podem disparar intenções incorretas.
> - **Ironia e negação não detectadas:** `"Eu odeio tacacá"` dispara a intenção de comida normalmente, pois o bot encontra a keyword `tacacá` e ignora o `"odeio"`.
> - **Múltiplas intenções em uma frase:** `"quero comer tacacá no ver-o-peso"` só dispara a primeira intenção que bater, ignorando as demais.
> - **Foco regional:** O enunciado previa 6 regiões; optou-se por cobrir apenas o Pará com maior profundidade. Essa é uma decisão de projeto assumida.
>
> **Exemplo de falha clássica:**
> *Usuário:* "Eu odeio tacacá"
> *Bot:* "Eita, falou de comida é comigo mesmo! Aqui a gente tem o Tacacá pra tomar no fim da tarde..."
> *(O bot detecta a keyword `tacacá` e ignora completamente a negação)*

---

## Como Executar

**Pré-requisitos:** Python 3.7+ e Flask instalado.

```bash
pip install flask
```

### Modo terminal
```bash
python main.py
```

### Modo web
```bash
python server.py
```
Acesse `http://localhost:5000` no navegador.

---

O histórico de todas as conversas é salvo automaticamente em `historico_conversas.txt`.
