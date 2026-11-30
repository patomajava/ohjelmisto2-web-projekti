from peliprojekti.main import peli_uusi, pelaajan_vuoro

def initializeGame(nimi, ika):
    return peli_uusi(nimi, ika)

def getGameState(valinta):
    pelin_tiedot = pelaajan_vuoro(valinta)

    tiedot = None
    return pelin_tiedot