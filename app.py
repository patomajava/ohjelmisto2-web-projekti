from flask import Flask, render_template, jsonify, request, redirect, url_for
from peliprojekti.gamestate import getGameState, initializeGame, getCurrentState, listaa_tallennukset, loadGame

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/peli_uusi", methods=["GET", "POST"])
def peli_uusi():

    if request.method == "POST":

        nimi = (request.form.get("pelaajan_nimi") or "").strip()
        try:
            ika = int(request.form.get("pelaajan_ika") or "")
        except ValueError:
            return render_template("peli_uusi.html")
            

        if not nimi or not ika:
            return render_template("peli_uusi.html")

        initializeGame(nimi, ika)

        return redirect(url_for("peli"))

    return render_template("peli_uusi.html")

@app.route("/peli_lataa", methods=["GET", "POST"])
def peli_lataa():

    if request.method == "POST":
        tallennus = request.form.get("tallennus")

        try:
            loadGame(tallennus)
        except (OSError, KeyError, ValueError, TypeError):
            return render_template("peli_lataa.html", tallennukset=listaa_tallennukset(), virhe=True)

        return redirect(url_for("peli"))

    return render_template("peli_lataa.html", tallennukset=listaa_tallennukset(), virhe=False)

@app.route("/peli")
def peli():
    return render_template("peli.html")

@app.route("/tulokset")
def tulokset():
    return render_template("tulokset.html")

@app.route("/pelin_tilanne")
def pelin_tilanne():
    valinta = request.args.get("valinta", -1, type=int)
    return jsonify(getGameState(valinta))

@app.route("/uusi_peli_lataus")
def uusi_peli_lataus():
    return jsonify(getCurrentState())


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=3000, use_reloader=True)