# Kryssord
## Dagens ord (prototype)

`dagens-ord/index.html` er en enkel nettside for iPad med to rolige ordspill:

- **Kryssord** med store ruter, norsk tastatur på skjermen og hint («Vis en bokstav», «Vis hele ordet», «Sjekk»).
- **Ordjakt** der man trykker på første og siste bokstav, eller drar med fingeren.

Ingen tidsfrist eller poeng. Ni temaer med rundt 370 ord: jul, mat og kjøkken, dyr og natur, hjemme, på gården, Norge rundt, hage og blomster, klær og håndarbeid, før i tiden. Temaet skifter av seg selv for hver nye oppgave og står øverst på skjermen. Nivået velges nederst til høyre inne i hvert spill og huskes hver for seg (kryssord starter på Middels, ordjakt på Lett). Tre nivåer: «Lett» fyller ut første bokstav, «Middels» har vanlige hint, og «Vanskelig» har korte hint som i kryssordbladene (med knappen «Enklere hint»), flere ord og ordjakt også på skrå.

Ordene står i `RAW` i `index.html` som `ORD|vanlig hint|kort hint`. Fremdriften lagres i nettleseren.

Åpne filen i Safari og velg «Legg til på Hjem-skjerm» for å bruke den som en app.
