from flask import Flask, render_template, request, jsonify
from preprocessamento import normalizar_texto
from regras import identificar_intencao_e_responder
from logs import registrar_log

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    mensagem = data.get('message', '').strip()

    if not mensagem:
        return jsonify({'response': ''})

    texto_processado = normalizar_texto(mensagem)
    resposta = identificar_intencao_e_responder(texto_processado)
    registrar_log(mensagem, resposta)

    return jsonify({'response': resposta})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
