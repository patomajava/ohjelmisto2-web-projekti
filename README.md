# Ohjelmisto 2 - Web-peliprojekti

## Peliprojekti

Postapokalyptinen tekstiseikkailu selaimessa. Heräätte janoon, ja juomavettä on vain presidentin huvilassa. Peli päättyy, kun löydätte Graalin maljan.

## Ominaisuudet

- Huoneita, joiden välillä liikutaan ilmansuuntien mukaan. Voivat sisältää esineitä ja mekanismeja.
- Esineitä, joita voi noukkia, käyttää ja pudottaa (tavaraluettelon tilavuusraja on 10).
- Mekanismeja, kuten huonekaluläjä, ikkuna ja kaivinkone. Tällä hetkellä mekanismit voivat vain tukkia ilmansuuntia tietyssä huoneessa. Mekanismit voivat vaatia esineen ja olla kertakäyttöisiä, ja kaivinkone johtaa omaan alavalikkoonsa.
- Pelin tallennus JSON-tiedostoon pelaajan nimellä.
- Voittosivu, kun Graalin malja löytyy.

## Vaatimukset

- Python 3.10 tai uudempi.
- Flask.

## Palvelimen käynnistäminen

- Palvelimen voi käynnistää paikallisena suorittamalla app.py-tiedoston.
- Ohjelman saa käynnistettyä Renderissä käyttämällä tätä linkkiä: https://ohjelmisto2-web-peliprojekti.onrender.com/

## Pelaaminen

1. Aloita uusi peli etusivulta ja anna nimi ja ikä.
2. Pelin teksti ja kunkin numeronäppäimen toiminto näkyvät ylhäällä. Valitse toiminto painamalla valikon numeroa vastaavaa nappia (1-10).
3. Vasemmalla näkyvät huoneen esineet ja mekanismit, oikealla tavaraluettelo.
4. "Tallenna ja poistu pelistä" -nappi tallentaa pelin ja palaa etusivulle.
5. Peli päättyy, kun saatte Graalin maljan.

## Tiedostorakenne

- app.py: Flask-palvelin ja reitit.
- peliprojekti/main.py: pelin maailma, pelaajan vuorot ja tallentaminen.
- peliprojekti/gamestate.py: rajapinta Flaskin ja mainin välillä.
- peliprojekti/pelaaja.py: Pelaaja-luokka.
- peliprojekti/huoneet.py: Huone- ja Tyhja-luokat.
- peliprojekti/esineet.py: Esine- ja Luettava-luokat.
- peliprojekti/mekanismit.py: Mekanismi-, Este- ja Kaivinkone-luokat.
- templates/: HTML-sivut.
- static/: CSS ja JavaScript.

## Tekijät

**Aatu, Edi, Lauri, Wille**
