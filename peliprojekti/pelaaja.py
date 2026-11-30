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
        if suunta == "P":
            if self.sijainti.pohjoisessa.nimi == "ei mitään":
                print ("Pohjoisessa ei ole mitään.")
            elif self.sijainti.pohjoinen_estetty == True:
                print ("Reitillä pohjoiseen on este!")
            else:
                self.sijainti = self.sijainti.pohjoisessa
        if suunta == "I":
            if self.sijainti.idassa.nimi == "ei mitään":
                print ("Idässä ei ole mitään.")
            elif self.sijainti.ita_estetty == True:
                print ("Reitillä itään on este!")
            else:
                self.sijainti = self.sijainti.idassa
        if suunta == "E":
            if self.sijainti.etelassa.nimi == "ei mitään":
                print ("Etelässä ei ole mitään.")
            elif self.sijainti.etela_estetty == True:
                print ("Reitillä etelään on este!")
            else:
                self.sijainti = self.sijainti.etelassa
        if suunta == "L":
            if self.sijainti.lannessa.nimi == "ei mitään":
                print ("Lännessä ei ole mitään.")
            elif self.sijainti.lansi_estetty == True:
                print ("Reitillä länteen on este!")
            else:
                self.sijainti = self.sijainti.lannessa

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
        tarinateksti += self.sijainti.luettele_esineet()
        tarinateksti += self.sijainti.luettele_mekanismit()

        tarinateksti += (f"\nPohjoisessa on {self.sijainti.pohjoisessa.nimi}. Idässä on {self.sijainti.idassa.nimi}. Etelässä on {self.sijainti.etelassa.nimi}. Lännessä on {self.sijainti.lannessa.nimi}.")
        return tarinateksti

    def kayta_esine(self, esine_numero):
        esine_numero -= 1
        try:
            if esine_numero < len(self.esineet):
                print (f"Käytitte seuraavan esineeen: {self.esineet[esine_numero].nimi}.")
                tarinateksti = self.esineet[esine_numero].kayta_esine()
        except IndexError:
            print ("Numero ei ole listalla.")
        return tarinateksti


    def lisaa_esine(self, esine):
        if self.tilavuusraja >= self.tilavuus + esine.tilavuus:
            self.esineet.append(esine)
            self.tilavuus += esine.tilavuus
            tarinateksti = (f"Saitte seuraavan esineeen: {esine.nimi}.")
            if esine.printtaaja == True:
                esine.kayta_esine()
            return True, tarinateksti # Esineen lisääminen tapahtuu.
        else:
            tarinateksti = (f"Esine ei mahdu tavaraluetteloonne. ({self.tilavuus} / {self.tilavuusraja}. Esineen tilavuus on {esine.tilavuus})")
            return False, tarinateksti # Esineen lisääminen ei tapahdu.

    def pudota_esine(self, esine_numero):
        esine_numero -= 1
        try:
            if esine_numero < len(self.esineet):
                self.sijainti.esineet.append(self.esineet[esine_numero])
                self.tilavuus -= self.esineet[esine_numero].tilavuus
                tarinateksti = (f"Pudotitte maahan seuraavan esineeen: {self.esineet[esine_numero].nimi}.")
                self.esineet.remove(self.esineet[esine_numero])
        except IndexError:
            print ("Numero ei ole listalla.")
        return tarinateksti

    def luettele_esineet(self):
        numero = 0
        tarinateksti = ("\nTeillä on seuraavat esineet:")
        for esine in self.esineet:
            numero += 1
            tarinateksti += (f"{numero}: {esine.nimi}")
        return tarinateksti

    def serialisoi_esineet(self):
        self.esineet_serialisoitu = []
        for esine in self.esineet:
            self.esineet_serialisoitu.append(esine.nimi)
        return self.esineet_serialisoitu