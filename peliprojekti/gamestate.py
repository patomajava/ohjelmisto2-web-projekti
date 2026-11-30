from peliprojekti.main import peli_uusi, pelaajan_vuoro

def initializeGame():
    return peli_uusi()

def getGameState(valinta):
    pelin_tiedot = pelaajan_vuoro(valinta)

    tiedot = None
    return pelin_tiedot