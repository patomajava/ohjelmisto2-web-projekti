from flask import Flask, render_template, jsonify, request
from peliprojekti.gamestate import getGameState, initializeGame, getCurrentState, listaa_tallennukset, loadGame

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/peli_uusi", methods=["GET", "POST"])
def peli_uusi():

    if request.method == "POST":

        nimi = request.form.get("pelaajan_nimi")
        ika = request.form.get("pelaajan_ika")
        initializeGame(nimi, ika)

        return render_template("/peli.html", nimi=nimi, ika=ika)

    return render_template("peli_uusi.html")

@app.route("/peli_lataa", methods=["GET", "POST"])
def peli_lataa():

    if request.method == "POST":
        tallennus = request.form.get("tallennus")

        loadGame(tallennus)

        return render_template("peli.html")

    tallennukset = listaa_tallennukset()

    return render_template(
        "peli_lataa.html",
        tallennukset=tallennukset
    )

@app.route("/peli")
def peli():
    return render_template("peli.html")

@app.route("/tulokset")
def tulokset():
    return render_template("tulokset.html")

@app.route("/pelin_tilanne")
def pelin_tilanne():
    valinta = request.args.get("valinta", type=int)
    return jsonify(getGameState(valinta))

@app.route("/uusi_peli_lataus")
def uusi_peli_lataus():
    return jsonify(getCurrentState())


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=3000, use_reloader=True)