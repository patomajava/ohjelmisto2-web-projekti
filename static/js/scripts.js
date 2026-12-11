"use strict";

// HTML sivujen navigointi painikkeilla
const nappi_uusi = document.getElementById("uusi-peli");
const nappi_lataa = document.getElementById("lataa-peli");
const nappi_poistu = document.getElementById("poistu");
const valintanapit = document.querySelectorAll(".pelinappi");

nappi_uusi?.addEventListener("click", () => {window.location.href = "/peli_uusi"});
nappi_lataa?.addEventListener("click", () => {window.location.href = "/peli_lataa"});

valintanapit?.forEach(nappi => {
    nappi.addEventListener("click", (event) => {
        paivitaPeli(event.currentTarget.dataset.valinta);
    });
});

nappi_poistu?.addEventListener("click", async () => {
    if (document.getElementById("nykyinen_huone")) {
        await paivitaPeli(0);
    }
    window.location.href = "/";
});

function riveiksi(arvo) {
    if (Array.isArray(arvo)) {
        return arvo;
    }
    if (typeof arvo === "string") {
        return arvo.split("\n").filter(rivi => rivi.trim() !== "");
    }
    return [];
}

function paivitaNaytto(data) {
    if (data.voitto) {
        window.location.href = "/tulokset";
        return;
    }
    nykyinen_huone(data);
    tarinatekstit(data);
    kontrollit(data);
    tavaraluettelo(data);
    esineet_ja_mekanismit(data);
}

// Uuden pelin alustus ja ensimmäisen pelitilanteen fetchaus
async function uusiPeli() {
    try {
        const response = await fetch("/uusi_peli_lataus");
        if (!response.ok) {
            throw new Error("HTTP-virhe. Koodi: " + response.status);
        }
        const data = await response.json();
        paivitaNaytto(data);
        return;
    }
    catch (error) {
        console.log("Virhe datan haussa: ", error);
    }
}

// Flask serveriltä pelitilanteen fetchaus
async function paivitaPeli(valinta) {
    try {
        const response = await fetch(`/pelin_tilanne?valinta=${valinta}`);
        if (!response.ok) {
            throw new Error("HTTP-virhe. Koodi: " + response.status);
        }
        const data = await response.json();
        paivitaNaytto(data);
        return;
    }
    catch (error) {
        console.log("Virhe datan haussa: ", error);
    }
}

// Seuraavat funktiot päivittävät eri kohtia pelialueesta
function nykyinen_huone(data) {
    const tekstilaatikko = document.getElementById("nykyinen_huone");
    tekstilaatikko.textContent = data.sijainti ?? "";
    return
}

function tarinatekstit(data) {
    const tekstilaatikko = document.getElementById("tarinateksti");
    tekstilaatikko.replaceChildren();
    const rivit = String(data.tarinateksti ?? "").split("\n");
    rivit.forEach((rivi, i) => {
        if (i > 0) {
            tekstilaatikko.appendChild(document.createElement("br"));
        }
        tekstilaatikko.appendChild(document.createTextNode(rivi));
    });
    return
}

function taytaLista(id, arvot) {
    const lista = document.getElementById(id);
    lista.replaceChildren();
    for (const arvo of riveiksi(arvot)) {
        const item = document.createElement("li");
        item.textContent = arvo;
        lista.appendChild(item);
    }
}

function kontrollit(data) {
    taytaLista("kontrollit", data.kontrollit);
    return
}

function tavaraluettelo(data) {
    taytaLista("tavaraluettelo", data.tavaraluettelo);
    return
}

function esineet_ja_mekanismit(data) {
    taytaLista("esineet_ja_mekanismit", data.esineet_ja_mekanismit);
    return
}

if (document.getElementById("nykyinen_huone")) {
    uusiPeli();
}

document.addEventListener("keydown", function(event) {
    const nappi = event.key;
    if (nappi >= "0" && nappi <= "9") {
        let i;
        if (nappi === "0") {
            i = 9;
        } else {
            i = Number(nappi) - 1;
        }
        if (valintanapit[i]) {
            valintanapit[i].click();
        }
    }
});