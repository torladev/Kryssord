# Kryssord
## Dagens ord (prototype)

`dagens-ord/index.html` er en enkel nettside for iPad med to rolige ordspill:

- **Kryssord** med store ruter og norsk tastatur på skjermen. Det er ingen hjelpeknapper. Riktige ord blir grønne, og er et ord fylt helt ut men feil, blir de feile rutene markert i oransje.
- **Ordjakt** der man trykker på første og siste bokstav, eller drar med fingeren. Knappen «Hjelp meg å finne et ord» viser hvor et ord begynner.

Ingen tidsfrist eller poeng. Ni temaer med rundt 370 ord: jul, mat og kjøkken, dyr og natur, hjemme, på gården, Norge rundt, hage og blomster, klær og håndarbeid, før i tiden. Temaet skifter av seg selv for hver nye oppgave og står øverst på skjermen.

Nivået byttes med knappen «Nivå» øverst ved datoen (Lett → Middels → Vanskelig), og kryssord og ordjakt husker hvert sitt nivå (kryssord starter på Middels, ordjakt på Lett). Er hun midt i en oppgave, gjelder det nye nivået fra neste.

- **Lett:** første bokstav er fylt ut, færre ord.
- **Middels:** første bokstav er fylt ut, vanlige hint.
- **Vanskelig:** korte hint som i kryssordbladene, ingen hjelpebokstaver, flere ord og ordjakt også på skrå.

Ordene står i `RAW` i `index.html` som `ORD|vanlig hint|kort hint`. Fremdriften lagres i nettleseren.

Åpne siden i Safari og velg «Legg til på Hjem-skjerm» for å bruke den som en app.

## Norsk ord (versjon for Mark)

`mark/index.html` er samme app for en voksen som lærer norsk: https://torladev.github.io/Kryssord/mark/

- 20 temaer: de ni fra «Dagens ord» pluss På puben, Jobb og kontor, Byen og transport, Reise og ferie, Fritid og sport, Kropp og helse, Følelser og familie, Tid og datoer, Skole og språk, Mobil og internett og Handel og penger (rundt 670 ord).
- Design inspirert av en irsk pub: stout-svart, kremhvite ruter, gull og kløvergrønt.
- Egen lagring, så fremdriften ikke blandes med «Dagens ord». Begge spill starter på Lett.

Filen lages av skriptet `mark/lag-mark.py` ut fra `dagens-ord/index.html` og ordlisten `mark/ord-mark.txt`. Endre ikke `mark/index.html` direkte. Kjør `python3 mark/lag-mark.py` etter endringer i «Dagens ord», så får Mark dem også.
