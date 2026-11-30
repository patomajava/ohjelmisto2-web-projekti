from peliprojekti.main import peli_uusi, pelaajan_vuoro

def initializeGame():
    return peli_uusi()

def getGameState(valinta):
    pelin_tiedot = pelaajan_vuoro(valinta)

    tiedot = None
    return pelin_tiedot

    tiedot = {
        "nykyinen_huone": "Huone1",
        "tarinateksti": "Tarinateksti 1",
        "kontrollit": {
            "kontrolli1": "Liiku",
            "kontrolli2": "Katso ympärillesi"
        },
        "tavaraluettelo": {
            "tieto1": "Tavara 1",
            "tieto2": "Tavara 2"
        },
        "esineet_ja_mekanismit": {
            "tieto1": "Esine 1",
            "tieto2": "Mekanismi 1"
        }
        # "pelaajan_nimi": nimi,
        # "pelaajan_ika": ika,
        # "nykyinen_huone": huone,
        # "siirryttavat_huoneet": siirryttavat_huoneet
        # "esineet_ja_mekanismit": esineet_ja_mekanismit
        # "tavaraluettelo": tavaraluettelo
    }