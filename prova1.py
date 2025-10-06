from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route('/calculadora/soma/<int:n1>/<int:n2>') #Definindo uma rota
def soma(n1, n2):
    return f"Somando os valores {n1} e {n2} = {n1 + n2}"

@app.route('/calculadora/divisao/<int:n1>/<int:n2>')
def divisao(n1, n2):
    if n2 == 0:
        return f'Esta invalido'
    else:
        return f'Dividindo os valores {n1} e {n2} = {n1 / n2}'
    
@app.route('/calculadora/multiplicacao/<int:n1>/<int:n2>')
def multiplicacao(n1, n2):
    return f'Multiplicando os valores {n1} e {n2} = {n1 * n2}'

@app.route('/calculadora/subtracao/<int:n1>/<int:n2>')
def subtracao(n1, n2):
    return f'Subtraindo os valores {n1} e {n2} = {n1 - n2}'


if __name__ == "__main__":
    app.run(debug=True)