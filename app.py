from flask import Flask

app = Flask (__name__)

@app.route('/')
def home():
    return "site de sinopose de filmes"

@app.route('/FilmeDoJacóci') #CamelCase BrasileiraoPalmeirasCampeao😶‍🌫️
def movie():
    return "Os Sem Floresta, Recomandação Minha pq sim "

@app.route('/MyFriendJebasIsNotHere')
def jacosi():
    return "jebinhas is the worst"

if __name__ == '__main__':
    app.run(host = '0.0.0.0',port=8000)