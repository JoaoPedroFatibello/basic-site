from flask import Flask
import random

app = Flask(__name__)

facts_list = [
    "A maioria das pessoas que sofre de dependência tecnológica sente um forte estresse quando fica fora da área de cobertura de rede ou não pode usar seus dispositivos",
    "De acordo com um estudo realizado em 2018, mais de 50% das pessoas entre 18 e 34 anos se consideram dependentes de seus smartphones.",
    "O estudo da dependência tecnológica é uma das áreas mais relevantes da pesquisa científica moderna"
]

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>\n<a href='/facts'>Veja um fato aleatório!</a> "

@app.route("/profile")
def profile():
    return "<h1>Esse é o meu perfil!</h1>"

@app.route("/facts")
def facts():
    return f'<h2>{random.choice(facts_list)}</h2>'

@app.route("/secret")
def secret():
    return "<h1>Essa é uma página secreta! Você não deveria estar aqui!</h1>"

app.run(debug=True)
