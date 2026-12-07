class Pelaaja():
    def __init__(self, nimi, sijainti, ika):
        self.nimi = nimi
        self.esineet = []
        self.sijainti = sijainti
        self.ika = ika
        self.tilavuusraja = 10
        self.tilavuus = 0
        self.nykyinen_valikko = "pelaajavalikko" # Tämän perusteella pelaajan ohjaaminen toimii main.py:ssä.

    def liiku(self, suunta):
        self.suunta = suunta
        tarinateksti = ""
        if suunta == "P":
            if self.sijainti.pohjoisessa.nimi == "ei mitään":
                tarinateksti = "Pohjoisessa ei ole mitään."
            elif self.sijainti.pohjoinen_estetty == True:
                tarinateksti = "Reitillä pohjoiseen on este!"
            else:
                self.sijainti = self.sijainti.pohjoisessa
        if suunta == "I":
            if self.sijainti.idassa.nimi == "ei mitään":
                tarinateksti = "Idässä ei ole mitään."
            elif self.sijainti.ita_estetty == True:
                tarinateksti = "Reitillä itään on este!"
            else:
                self.sijainti = self.sijainti.idassa
        if suunta == "E":
            if self.sijainti.etelassa.nimi == "ei mitään":
                tarinateksti = "Etelässä ei ole mitään."
            elif self.sijainti.etela_estetty == True:
                tarinateksti = "Reitillä etelään on este!"
            else:
                self.sijainti = self.sijainti.etelassa
        if suunta == "L":
            if self.sijainti.lannessa.nimi == "ei mitään":
                tarinateksti = "Lännessä ei ole mitään."
            elif self.sijainti.lansi_estetty == True:
                tarinateksti = "Reitillä länteen on este!"
            else:
                self.sijainti = self.sijainti.lannessa
        return tarinateksti

    def katso_ymparille(self):
        tarinateksti = (f"Olette {self.sijainti.prepositio}. ")
        tarinateksti += (self.sijainti.kuvaus)
        if self.sijainti.pohjoinen_estetty == True:
            tarinateksti += ("\nPohjoiseen on pääsy estetty.")
        if self.sijainti.ita_estetty == True:
            tarinateksti += ("\nItään on pääsy estetty.")
        if self.sijainti.etela_estetty == True:
            tarinateksti += ("\nEtelään on pääsy estetty.")
        if self.sijainti.lansi_estetty == True:
            tarinateksti += ("\nLänteen on pääsy estetty.")

        suunnat = [("Pohjoisessa", self.sijainti.pohjoisessa), ("Idässä", self.sijainti.idassa), ("Etelässä", self.sijainti.etelassa), ("Lännessä", self.sijainti.lannessa)]
        for suunnan_nimi, huone in suunnat:
            if huone.nimi == "ei mitään":
                tarinateksti += (f"\n{suunnan_nimi} ei ole mitään.")
            else:
                tarinateksti += (f"\n{suunnan_nimi} on {huone.nimi}.")

        return tarinateksti

    def kayta_esine(self, esine_numero):
        esine_numero -= 1
        tarinateksti = "Numero ei ole listalla."
        if 0 <= esine_numero < len(self.esineet):
            tarinateksti = self.esineet[esine_numero].kayta_esine()
        return tarinateksti


    def lisaa_esine(self, esine):
        if self.tilavuusraja >= round(self.tilavuus + esine.tilavuus, 2):
            self.esineet.append(esine)
            self.tilavuus = round(self.tilavuus + esine.tilavuus, 2)
            tarinateksti = (f"Saitte seuraavan esineen: {esine.nimi}.")
            if esine.printtaaja == True:
                tarinateksti += "\n" + esine.kayta_esine()
            return True, tarinateksti # Esineen lisääminen tapahtuu.
        else:
            tarinateksti = (f"Esine ei mahdu tavaraluetteloonne. ({self.tilavuus} / {self.tilavuusraja}. Esineen tilavuus on {esine.tilavuus}) Pudottakaa ensin jokin esine.")
            return False, tarinateksti # Esineen lisääminen ei tapahdu.

    def pudota_esine(self, esine_numero):
        esine_numero -= 1
        tarinateksti = "Numero ei ole listalla."
        if 0 <= esine_numero < len(self.esineet):
            esine = self.esineet[esine_numero]
            self.sijainti.esineet.append(esine)
            self.tilavuus = round(self.tilavuus - esine.tilavuus, 2)
            tarinateksti = (f"Pudotitte maahan seuraavan esineen: {esine.nimi}.")
            self.esineet.remove(esine)
        return tarinateksti

    def luettele_esineet(self):
        return [esine.nimi for esine in self.esineet]

    def serialisoi_esineet(self):
        self.esineet_serialisoitu = []
        for esine in self.esineet:
            self.esineet_serialisoitu.append(esine.id)
        return self.esineet_serialisoitu