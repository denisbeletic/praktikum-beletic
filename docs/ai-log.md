# AI log

Za svako značajnije korištenje AI alata dodaj jedan zapis (najnoviji na vrh). Ne treba roman — tri do pet rečenica je dovoljno.

Ocjenjuje se **iskrenost i kritičnost**, ne koliko si AI koristio.

---

## Predložak

### YYYY-MM-DD · lab-XX · kratki naslov

- **Alat:** (npr. ChatGPT, Claude, Copilot, Cursor)
- **Za što:** što si tražio
- **Što je predložio:** ukratko ili poveznica na commit
- **Što sam provjerio / ispravio:** što nije radilo, što si promijenio, kako si testirao
- **Što sam naučio:**

---

## Zapisi

<!-- Tvoji zapisi ispod ove linije. -->

### 2026-11-02 · lab-02 · Ime .sh datoteke -> ```"$0"```

- **Alat:** Claude - Haiku 5.5
- **Za što:** Kako dobiti ime .sh datoteke?
- **Što je predložio:** Uporaba ```"$0"```
- **Što sam provjerio / ispravio:** Testirao sam sa ```echo "$0"```
- **Što sam naučio:** Postoje posebni parametri koji vraćaju ili rade razne stvari (kao npr. pozicijski argumenti, broj argumenata, izlazni status posljednje naredbe, itd).

---

### 2026-11-02 · lab-02 · Izostavljanje apsolutne putanje kod ```tar``` -> ```-C DIR```

- **Alat:** Claude - Haiku 5.5
- **Za što:** Kako spakirati direktorij ```docs/``` bez da se spakira njegova cijela apsolutna putanja?
- **Što je predložio:** Uporaba ```tar``` s ```-C DIR``` zastavicom
- **Što sam provjerio / ispravio:** Morao sam promijeniti ciljani direktorij za zastavicu, prvo ulazi u roditeljski direktorij ```target_direktorij/..``` umjesto ```target_direktorij```
- **Što sam naučio:** ```-C DIR``` zastavica se koristi da bi ```tar``` prvo ušao u ciljani direktorij, prije nego što počne sa pakiranjem. Sve što slijedi tražiti će relativno u toj mapi, tako da arhiva neće imati apsolutnu putanju.

---

### 2026-11-02 · lab-02 · Izostavljanje mapa sa Git-a -> ```.gitignore```

- **Alat:** Claude - Haiku 5.5
- **Za što:** Kako ignorirati mapu backup_docs/ u Git-u?
- **Što je predložio:** Dodati mapu u ```.gitignore```
- **Što sam provjerio / ispravio:** Sintaksa pisanja unutar ```.gitignore```-a, provjera ako se nalazi u korijenu i provjerio sa ```git status```
- **Što sam naučio:** ```.gitignore``` je posebno namijenjen kako bi mogli izostaviti određene stvari sa Git-a. Mora se nalaziti u korijenu repo-a da bi vrijedio za cijeli projekt.

---
