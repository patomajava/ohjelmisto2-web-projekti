from peliprojekti.main import peli_uusi, pelaajan_vuoro, pelaaja, pelin_data_hae

pelin_tila = None

def initializeGame(nimi, ika):
    global pelin_tila
    pelin_tila = peli_uusi(nimi, ika)
    return pelin_tila

def getGameState(valinta):
    global pelin_tila
    pelin_tila = pelaajan_vuoro(valinta)
    return pelin_tila

def getCurrentState():
    if pelin_tila is None:
        return pelin_data_hae(pelaaja, "Nukuitte niin huonosti...", ["Liiku", "Katso ympärille", "Käytä esine tavaraluettelossa", "Nouki esine ympäristöstä", "Vuorovaikuta mekanismin kanssa"])
    return pelin_tila