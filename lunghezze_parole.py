# -*- coding: utf-8 -*-
"""
Questo script definisce una funzione che prende in input una lista di parole (stringhe)
e restituisce una lista di interi che rappresentano la lunghezza di ciascuna parola.

Può essere eseguito direttamente in VSCode o da terminale con:
    python nomefile.py
"""

def lunghezze_parole(A):
    """
    Data una lista A contenente parole (stringhe),
    restituisce una lista B contenente le lunghezze delle parole.
    
    Parametri:
        A (list): lista di stringhe.
    
    Ritorna:
        list: lista di interi con le lunghezze delle parole.
    """
    
    # Creiamo la lista B usando una list comprehension
    B = [len(parola) for parola in A]
    
    # Ritorniamo la lista B come risultato
    return B


# Esempio di utilizzo
if __name__ == "__main__":
    # Lista di parole di esempio
    A = ["ciao", "mondo", "python", "chatgpt"]
    
    # Chiamiamo la funzione per ottenere le lunghezze
    B = lunghezze_parole(A)
    
    # Stampiamo il risultato a schermo
    print("Lista originale:", A)
    print("Lunghezze parole:", B)
