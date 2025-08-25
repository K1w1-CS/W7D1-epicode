import random     # importo il modulo random per scegliere caratteri a caso
import string     # importo string per avere a disposizione lettere, numeri e simboli

# funzione che genera una password
def genera_password(tipo):
    # se l'utente sceglie una password semplice
    if tipo == "semplice":
        # creo un insieme di caratteri: lettere (maiuscole e minuscole) e numeri
        caratteri = string.ascii_letters + string.digits
        password = ""   # la password parte vuota
        # faccio un ciclo che si ripete 8 volte
        for i in range(8):
            # ad ogni giro aggiungo un carattere casuale
            password = password + random.choice(caratteri)
        return password   # alla fine ritorno la password generata

    # se l'utente sceglie una password complicata
    elif tipo == "complicata":
        # creo un insieme di caratteri: lettere, numeri e anche simboli ascii
        caratteri = string.ascii_letters + string.digits + string.punctuation
        password = ""   # la password parte vuota
        # faccio un ciclo che si ripete 20 volte
        for i in range(20):
            # ad ogni giro aggiungo un carattere casuale
            password = password + random.choice(caratteri)
        return password   # ritorno la password complicata

    # se l'utente scrive un tipo che non esiste
    else:
        return "Tipo non valido"

# qui faccio delle prove
print("Password semplice:", genera_password("semplice"))
print("Password complicata:", genera_password("complicata"))
