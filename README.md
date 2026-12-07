# Ohjelmisto 2 - Web-projekti

## Peliprojekti

Suomenkielinen tekstiseikkailu selaimessa. Hyökyaalto on tulvinut maailman, ja ilma on loppumassa. Olette janoinen, ja juomavettä on enää presidentin huvilassa. Peli päättyy, kun löydätte Graalin maljan.

# Ominaisuudet

- Huoneita, joiden välillä liikutaan ilmansuuntien mukaan
- Esineitä, joita voi noukkia, käyttää ja pudottaa (tavaraluettelon tilavuusraja on 10)
- Mekanismeja, kuten huonekaluläjä, ikkuna ja kaivinkone
- Pelin tallennus JSON-tiedostoon pelaajan nimellä
- Voittosivu, kun Graalin malja löytyy

# Vaatimukset

- Python 3.10 tai uudempi
- Flask

# Pelaaminen

1. Aloita uusi peli etusivulta ja anna nimi ja ikä.
2. Pelin teksti ja valikko näkyvät ylhäällä. Valitse toiminto painamalla valikon numeroa vastaavaa nappia (1-10).
3. Vasemmalla näkyvät huoneen esineet ja mekanismit, oikealla tavaraluettelo.
4. "Tallenna ja poistu pelistä" -nappi tallentaa pelin ja palaa etusivulle.
5. Peli päättyy, kun saatte Graalin maljan.

# Tiedostorakenne

- app.py: Flask-palvelin ja reitit
- peliprojekti/main.py: pelin maailma, pelaajan vuorot ja tallentaminen
- peliprojekti/gamestate.py: rajapinta Flaskin ja pelilogiikan välillä
- peliprojekti/pelaaja.py: Pelaaja-luokka
- peliprojekti/huoneet.py: Huone- ja Tyhja-luokat
- peliprojekti/esineet.py: Esine- ja Luettava-luokat
- peliprojekti/mekanismit.py: Mekanismi-, Este- ja Kaivinkone-luokat
- templates/: HTML-sivut
- static/: CSS ja JavaScript

# Tekijät

**Aatu, Edi, Lauri, Wille**
