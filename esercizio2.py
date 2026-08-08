#
# File: Esercizio2.py
#
# Description: Esercizio 2: "Analisi di un testo"
#


testo = '''
Day after day, day after day,
We stuck, nor breath nor motion;
As idle as a painted ship
Upon a painted ocean.

Water, water, every where,
And all the boards did shrink;
Water, water, every where,
Nor any drop to drink.

The very deep did rot: O Christ!
That ever this should be!
Yea, slimy things did crawl with legs
Upon the slimy sea.

About, about, in reel and rout
The death-fires danced at night;
The water, like a witch's oils,
Burnt green, and blue and white.
'''      #salvo nella variabile testo l'estratto su cui devo lavorare#


def pulisci_parola(parola):      #creo una funzione che elimina la punteggiatura da una parola#
    parola_pulita = ""      #creo una stringa vuota in cui salverò i caratteri validi#

    for carattere in parola:      #scorro tutti i caratteri presenti nella parola#
        if carattere.isalnum():      #controllo se il carattere è una lettera oppure un numero#
            parola_pulita += carattere.lower()      #aggiungo il carattere in minuscolo alla parola pulita#

    return parola_pulita      #restituisco la parola senza punteggiatura e in minuscolo#


def conta_righe_non_vuote(testo_da_analizzare):      #creo una funzione che conta le righe che contengono del testo#
    contatore = 0      #inizializzo a zero il numero delle righe non vuote#

    for riga in testo_da_analizzare.splitlines():      #divido il testo in righe e le scorro una alla volta#
        if riga.strip() != "":      #controllo che la riga non sia vuota dopo aver tolto gli spazi#
            contatore += 1      #aumento di uno il numero delle righe non vuote#

    return contatore      #restituisco il numero di righe non vuote#


def conta_parole(testo_da_analizzare):      #creo una funzione che conta tutte le parole del testo#
    parole = testo_da_analizzare.split()      #divido il testo in parole usando spazi e ritorni a capo#
    return len(parole)      #restituisco il numero di elementi contenuti nella lista delle parole#


def conta_alfanumerici(testo_da_analizzare):      #creo una funzione che conta i caratteri alfanumerici#
    contatore = 0      #inizializzo a zero il numero di caratteri trovati#

    for carattere in testo_da_analizzare:      #scorro tutti i caratteri del testo#
        if carattere.isalnum():      #controllo se il carattere è una lettera oppure un numero#
            contatore += 1      #aumento di uno il contatore dei caratteri alfanumerici#

    return contatore      #restituisco il totale dei caratteri alfanumerici#


def conta_lettera(testo_da_analizzare, lettera):      #creo una funzione che conta quante volte compare una lettera#
    testo_minuscolo = testo_da_analizzare.lower()      #trasformo il testo in minuscolo per ignorare le maiuscole#
    lettera_minuscola = lettera.lower()      #trasformo anche la lettera scelta in minuscolo#
    return testo_minuscolo.count(lettera_minuscola)      #conto e restituisco quante volte la lettera compare nel testo#


def sostituisci_parole(testo_da_modificare):      #creo una funzione che sostituisce day, water e about con PYTHON#
    risultato = testo_da_modificare      #copio il testo in una nuova variabile che potrò modificare#

    for parola in ["day", "water", "about"]:      #scorro le tre parole che devo sostituire#
        risultato = risultato.replace(parola, "PYTHON")      #sostituisco la versione tutta minuscola della parola#
        risultato = risultato.replace(parola.capitalize(), "PYTHON")      #sostituisco la versione con l'iniziale maiuscola#

    return risultato      #restituisco il testo con tutte le sostituzioni effettuate#


def parole_dispari_maiuscole(testo_da_modificare):      #creo una funzione che mette in maiuscolo le parole in posizione dispari#
    righe_risultato = []      #creo una lista vuota in cui salverò le righe modificate#
    posizione = 1      #parto dalla posizione uno perché la prima parola è in posizione dispari#

    for riga in testo_da_modificare.strip().splitlines():      #scorro tutte le righe del testo#
        nuove_parole = []      #creo una lista vuota per le parole della riga che sto modificando#

        for parola in riga.split():      #scorro tutte le parole presenti nella riga#
            if posizione % 2 != 0:      #controllo se la posizione della parola è dispari#
                nuove_parole.append(parola.upper())      #aggiungo la parola trasformata in maiuscolo#
            else:
                nuove_parole.append(parola)      #se la posizione è pari aggiungo la parola senza modificarla#

            posizione += 1      #aumento la posizione prima di passare alla parola successiva#

        righe_risultato.append(" ".join(nuove_parole))      #unisco le parole e aggiungo la nuova riga alla lista#

    return "\n".join(righe_risultato)      #unisco le righe con il ritorno a capo e restituisco il nuovo testo#


def inverti_righe(testo_da_modificare):      #creo una funzione che inverte le righe dal basso verso l'alto#
    righe = testo_da_modificare.strip().splitlines()      #divido il testo in una lista di righe#
    righe_invertite = righe[::-1]      #inverto l'ordine della lista usando lo slicing#
    return "\n".join(righe_invertite)      #riunisco le righe invertite e restituisco il testo#


def specchia_secondo_verso(testo_da_modificare):      #creo una funzione che scrive al contrario il secondo verso di ogni strofa#
    strofe = testo_da_modificare.strip().split("\n\n")      #divido il testo in strofe usando le righe vuote#
    nuove_strofe = []      #creo una lista vuota in cui salverò le strofe modificate#

    for strofa in strofe:      #scorro tutte le strofe del testo#
        versi = strofa.splitlines()      #divido la strofa nei suoi singoli versi#

        if len(versi) >= 2:      #controllo che la strofa possieda almeno due versi#
            versi[1] = versi[1][::-1]      #inverto carattere per carattere il secondo verso#

        nuove_strofe.append("\n".join(versi))      #riunisco i versi e aggiungo la strofa modificata alla lista#

    return "\n\n".join(nuove_strofe)      #riunisco le strofe lasciando una riga vuota tra loro#


def parole_comuni_alle_strofe(testo_da_analizzare):      #creo una funzione che trova le parole presenti in tutte le strofe#
    strofe = testo_da_analizzare.strip().split("\n\n")      #divido il testo nelle sue quattro strofe#
    insiemi_di_parole = []      #creo una lista in cui salverò l'insieme di parole di ogni strofa#

    for strofa in strofe:      #scorro una strofa alla volta#
        parole_strofa = set()      #creo un insieme vuoto che non conterrà parole ripetute#

        for parola in strofa.split():      #scorro tutte le parole della strofa#
            pulita = pulisci_parola(parola)      #tolgo la punteggiatura e trasformo la parola in minuscolo#

            if pulita != "":      #controllo che dopo la pulizia sia rimasto almeno un carattere#
                parole_strofa.add(pulita)      #aggiungo la parola all'insieme della strofa#

        insiemi_di_parole.append(parole_strofa)      #aggiungo alla lista l'insieme appena costruito#

    comuni = insiemi_di_parole[0]      #parto dalle parole presenti nella prima strofa#

    for insieme in insiemi_di_parole[1:]:      #scorro gli insiemi delle strofe successive#
        comuni = comuni & insieme      #mantengo soltanto le parole presenti anche nell'insieme corrente#

    return comuni      #restituisco le parole comuni a tutte le strofe#


def lista_parole_uniche(testo_da_analizzare):      #creo una funzione che produce la lista delle parole senza ripetizioni#
    parole_uniche = set()      #creo un insieme vuoto perché un insieme non accetta duplicati#

    for parola in testo_da_analizzare.split():      #scorro tutte le parole del testo#
        pulita = pulisci_parola(parola)      #elimino la punteggiatura e trasformo la parola in minuscolo#

        if pulita != "":      #controllo che la parola pulita non sia vuota#
            parole_uniche.add(pulita)      #aggiungo la parola all'insieme delle parole uniche#

    alfabetiche = sorted(parole_uniche)      #ordino prima le parole in ordine alfabetico#
    return sorted(alfabetiche, key=len)      #ordino poi le parole per lunghezza e restituisco la lista#


def conta_tutti_i_caratteri(testo_da_analizzare):      #creo una funzione che associa ogni carattere al numero di volte in cui compare#
    occorrenze = {}      #creo un dizionario vuoto in cui salverò caratteri e contatori#

    for carattere in testo_da_analizzare:      #scorro ogni carattere presente nel testo#
        occorrenze[carattere] = occorrenze.get(carattere, 0) + 1      #leggo il vecchio conteggio oppure zero e lo aumento di uno#

    return occorrenze      #restituisco il dizionario con le occorrenze di tutti i caratteri#


def conta_caratteri_alfanumerici(testo_da_analizzare):      #creo una funzione che conta solo lettere e numeri ignorando le maiuscole#
    occorrenze = {}      #creo il dizionario vuoto che conterrà i conteggi#

    for carattere in testo_da_analizzare.lower():      #trasformo il testo in minuscolo e scorro tutti i caratteri#
        if carattere.isalnum():      #controllo che il carattere sia una lettera oppure un numero#
            occorrenze[carattere] = occorrenze.get(carattere, 0) + 1      #aumento di uno il conteggio del carattere#

    return occorrenze      #restituisco il dizionario dei soli caratteri alfanumerici#


def main():      #creo la funzione principale che esegue tutti i punti dell'esercizio#
    print("Righe non vuote:", conta_righe_non_vuote(testo))      #calcolo e stampo il numero di righe non vuote#
    print("Parole:", conta_parole(testo))      #calcolo e stampo il numero totale di parole#
    print("Caratteri alfanumerici:", conta_alfanumerici(testo))      #calcolo e stampo il numero di caratteri alfanumerici#

    lettera = input("Inserisci una lettera da cercare: ").strip()      #chiedo all'utente la lettera che vuole cercare#

    while len(lettera) != 1 or not lettera.isalpha():      #continuo finché l'utente non inserisce una sola lettera#
        lettera = input("Inserisci una sola lettera: ").strip()      #richiedo la lettera quando il valore non è valido#

    print("La lettera compare", conta_lettera(testo, lettera), "volte.")
    print("\nTESTO CON LE SOSTITUZIONI")
    print(sostituisci_parole(testo))
    print("\nPAROLE IN POSIZIONE DISPARI MAIUSCOLE")
    print(parole_dispari_maiuscole(testo))
    print("\nRIGHE DAL BASSO VERSO L'ALTO")
    print(inverti_righe(testo))
    print("\nSECONDO VERSO DI OGNI STROFA A SPECCHIO")
    print(specchia_secondo_verso(testo))
    print("\nParole presenti in tutte le strofe:",
          sorted(parole_comuni_alle_strofe(testo)))
    print("\nLista delle parole uniche ordinate per lunghezza:")
    print(lista_parole_uniche(testo))
    print("\nOccorrenze di ogni carattere:")
    print(conta_tutti_i_caratteri(testo))
    print("\nOccorrenze dei soli caratteri alfanumerici:")
    print(conta_caratteri_alfanumerici(testo))


if __name__ == "__main__":      #controllo che il file sia stato avviato direttamente e non importato#
    main()      #avvio il programma chiamando la funzione principale#