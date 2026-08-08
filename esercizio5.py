#
# File: Esercizio5.py
#
# Description: Esercizio 5: "Problema delle N regine"
#

import argparse      #importo argparse per ricevere le opzioni da terminale#
import random      #importo random per mescolare le posizioni delle regine#
import time      #importo time per misurare il tempo della ricerca#


def soluzione_valida(soluzione):      #creo una funzione che controlla se le regine si attaccano#
    for colonna_1 in range(len(soluzione)):      #scorro la prima regina da confrontare#
        for colonna_2 in range(colonna_1 + 1, len(soluzione)):      #scorro le regine successive#
            distanza_colonne = colonna_2 - colonna_1      #calcolo la distanza tra le colonne#
            distanza_righe = abs(soluzione[colonna_2] - soluzione[colonna_1])      #calcolo la distanza tra le righe#

            if distanza_colonne == distanza_righe:      #controllo se le regine sono sulla stessa diagonale#
                return False      #restituisco False appena trovo un conflitto#

    return True      #restituisco True se nessuna coppia si attacca#


def trova_soluzioni(n, quante, limite_secondi=15, seme=None):
    generatore = random.Random(seme)      #creo il generatore casuale#
    candidata = list(range(n))      #creo una disposizione con una regina per ogni riga e colonna#
    soluzioni_uniche = []
    insieme_soluzioni = set()
    occorrenze = {}
    tentativi_per_soluzione = []
    tempi_per_soluzione = []
    tentativi_dall_ultima = 0
    inizio = time.perf_counter()
    tempo_ultima_soluzione = inizio

    while len(soluzioni_uniche) < quante:
        if time.perf_counter() - inizio >= limite_secondi:
            break

        generatore.shuffle(candidata)      #mescolo la disposizione per creare una nuova permutazione#
        tentativi_dall_ultima += 1

        if soluzione_valida(candidata):
            soluzione = tuple(candidata)      #trasformo la lista in tupla per usarla come chiave#
            occorrenze[soluzione] = occorrenze.get(soluzione, 0) + 1

            if soluzione not in insieme_soluzioni:
                adesso = time.perf_counter()
                soluzioni_uniche.append(soluzione)
                insieme_soluzioni.add(soluzione)
                tentativi_per_soluzione.append(tentativi_dall_ultima)
                tempi_per_soluzione.append(adesso - tempo_ultima_soluzione)
                tentativi_dall_ultima = 0
                tempo_ultima_soluzione = adesso

    return soluzioni_uniche, tentativi_per_soluzione, tempi_per_soluzione, occorrenze


def ruota_90_gradi(soluzione):
    n = len(soluzione)
    ruotata = [0] * n

    for colonna, riga in enumerate(soluzione):
        nuova_riga = colonna      #la vecchia colonna diventa la nuova riga#
        nuova_colonna = n - 1 - riga      #calcolo la nuova colonna#
        ruotata[nuova_colonna] = nuova_riga

    return tuple(ruotata)


def rotazioni(soluzione):
    rotazione_90 = ruota_90_gradi(soluzione)
    rotazione_180 = ruota_90_gradi(rotazione_90)
    rotazione_270 = ruota_90_gradi(rotazione_180)
    return [tuple(soluzione), rotazione_90, rotazione_180, rotazione_270]


def cerca_n_massimo(limite_secondi=15, n_massimo=20, seme=None):
    ultimo_n_riuscito = None

    for n in range(4, n_massimo + 1):
        seme_corrente = None if seme is None else seme + n
        soluzioni, _, _, _ = trova_soluzioni(
            n, 1, limite_secondi, seme_corrente
        )

        if len(soluzioni) == 0:
            break

        ultimo_n_riuscito = n
        print("Trovata una soluzione per N =", n)

    return ultimo_n_riuscito


def main():
    parser = argparse.ArgumentParser(description="Risoluzione delle N regine")
    parser.add_argument("--dimensione", type=int, default=8)
    parser.add_argument("--numero", type=int, default=10)
    parser.add_argument("--limite", type=float, default=15)
    parser.add_argument("--seme", type=int, default=None)
    parser.add_argument("--cerca-massimo", action="store_true")
    argomenti = parser.parse_args()

    soluzioni, tentativi, tempi, occorrenze = trova_soluzioni(
        argomenti.dimensione,
        argomenti.numero,
        argomenti.limite,
        argomenti.seme
    )

    for indice in range(len(soluzioni)):
        print("\nSoluzione", indice + 1, ":", soluzioni[indice])
        print("Tentativi necessari:", tentativi[indice])
        print("Tempo necessario:", tempi[indice], "secondi")

    if len(tempi) > 0:
        print("\nTempo medio:", sum(tempi) / len(tempi), "secondi")

    ripetute = {}

    for soluzione, numero_occorrenze in occorrenze.items():
        if numero_occorrenze > 1:
            ripetute[soluzione] = numero_occorrenze

    print("Soluzioni ripetute e numero di occorrenze:", ripetute)

    if argomenti.dimensione == 8:
        for soluzione in soluzioni[:5]:
            print("\nRotazioni di", soluzione)

            for angolo, soluzione_ruotata in zip(
                    [0, 90, 180, 270], rotazioni(soluzione)):
                print(angolo, "gradi:", soluzione_ruotata)

    if argomenti.cerca_massimo:
        massimo = cerca_n_massimo(
            argomenti.limite, seme=argomenti.seme
        )
        print("\nMassimo N trovato entro il limite:", massimo)


if __name__ == "__main__":
    main()