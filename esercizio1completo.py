#
# File: Esercizio1.py
#
# Author: Filippo Aversa
#
# Description: Esercizio 1: "Congettura di Collatz"
#

def is_pari(n):             #creo una funzione che riconosce se il numero dato n è pari o dispari, per farlo controllo se la divisione tra n e 2 dà resto 0#
    return n % 2 == 0       #l'espressione n % 2 == 0 restituisce già un valore booleano (True o False), quindi può essere ritornata direttamente senza usare if#


def chiedi_numero_positivo():      #creo una funzione che chiede all'utente un numero intero positivo#
    n = float(input("Inserisci un numero intero positivo: "))      #chiedo all'utente di inserire un numero e lo trasformo in float per poi renderlo eventualmente un intero#

    while n % 1 != 0 or n <= 0:      #continuo a chiedere il numero finché non è intero oppure è minore o uguale a 0#
        n = float(input("Numero non valido. Riprova: "))      #se il numero non è valido lo richiedo all'utente#

    return int(n)      #restituisco il numero trasformandolo in intero così nella sequenza non compariranno numeri con .0#


def genera_sequenza(n):      #creo una funzione che genera la sequenza di Collatz partendo dal numero n#
    lista = [n]      #creo una lista che contiene inizialmente solo il numero di partenza#

    while n != 1 and len(lista) < 100:      #continuo il ciclo finché n non diventa 1 e la sequenza non supera i 100 numeri#
        if is_pari(n):      #controllo se il numero è pari usando la funzione definita prima#
            n = n // 2      #se il numero è pari lo divido per 2#
        else:
            n = n * 3 + 1      #se il numero è dispari applico la regola 3n + 1#

        lista.append(n)      #aggiungo il nuovo valore calcolato alla lista della sequenza#

    return lista      #restituisco la lista completa della sequenza#


def analizza_sequenza(lista):      #creo una funzione che analizza la sequenza ottenuta#
    massimo = max(lista)      #trovo il valore massimo presente nella sequenza#
    lunghezza = len(lista)      #calcolo quanti numeri contiene la sequenza#
    somma = sum(lista)      #calcolo la somma di tutti i numeri della sequenza#
    return massimo, lunghezza, somma      #restituisco massimo, lunghezza e somma#


def ricerca(lista):      #creo una funzione che cerca nella sequenza i numeri divisibili per 5#
    trovato = False      #inizialmente suppongo di non aver trovato nessun numero divisibile per 5#
    print("Numeri divisibili per 5 nella sequenza:")      #stampo un messaggio per indicare cosa sto cercando#

    for n in lista:      #scorro tutti i numeri presenti nella lista#
        if n % 5 == 0:      #controllo se il numero è divisibile per 5#
            print(n)      #se lo è lo stampo#
            trovato = True      #se trovo almeno un numero divisibile per 5 cambio la variabile trovato in True per ricordare che ne ho trovato uno#

    if not trovato:      #se alla fine del ciclo non è stato trovato nessun numero divisibile per 5#
        print("Non ci sono numeri divisibili per 5 nella sequenza.")      #stampo un messaggio che lo indica#


def main():      #questa è la funzione principale che gestisce tutto il programma#
    x = int(input("Quanti numeri vuoi analizzare? "))      #chiedo all'utente quanti numeri vuole analizzare#

    numeri = []      #creo una lista vuota dove verranno salvati i numeri inseriti dall'utente#
    for i in range(x):      #ripeto l'operazione tante volte quanti sono i numeri richiesti#
        z = chiedi_numero_positivo()      #chiamo la funzione che chiede un numero positivo#
        numeri.append(z)      #aggiungo il numero inserito alla lista#

    for numero in numeri:      #scorro tutti i numeri inseriti dall'utente#
        print("\nAnalisi del numero:", numero)      #stampo quale numero sto analizzando e uso /n per tornare a capo ogni volta#

        sequenza = genera_sequenza(numero)      #genero la sequenza di Collatz per quel numero#
        massimo, lunghezza, somma = analizza_sequenza(sequenza)      #analizzo la sequenza ottenendo massimo, lunghezza e somma#

        print("Sequenza:", sequenza)      #stampo tutta la sequenza generata#
        print("Valore massimo ottenuto:", massimo)      #stampo il valore massimo della sequenza#
        print("Lunghezza sequenza:", lunghezza)      #stampo quanti numeri contiene la sequenza#
        print("Somma di tutti i numeri:", somma)      #stampo la somma di tutti i numeri#

        ricerca(sequenza)      #chiamo la funzione che cerca i numeri divisibili per 5#


main()      #avvio il programma chiamando la funzione principale#