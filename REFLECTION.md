# Reflektion · Dag 10

## Del 1

Fyll i innan du fortsätter till presentation 2.

| Fall | Indata | Vad ska regeln svara? | Vad svarade den efter återställningen? |
| --- | --- | --- | --- |
| Vanligt giltigt värde | 14 | | |
| Ogiltigt värde | -1 | | |
| Precis under gränsen | 0 | | |
| Precis på gränsen | 1 | | |
| Saknat värde | `None` | | |

1. Vilket test blev rött när du tillät noll dagar? Skriv vad testet väntade sig och vad funktionen gav.
2. Vilken kontroll lade du till i vart och ett av dina två tester? Vad betyder det att de nu visar `PASSED` i stället för `SKIPPED`?
3. Vad i domänregelns utformning gör att du kan pröva den utan inmatning i terminalen?

## Del 2

1. Vilket undantag väntade du dig vid ett försök med noll dagar? Vad visade listan efteråt?
2. Vad hände i 3A när transaktionsblocket togs bort? Vad läste den nya sessionen efter att du återställde det?
3. Vilka två saker kontrollerade du i 3B för att visa att exakt det första lånet fanns kvar?
4. Peka ut var lånetidsregeln nu finns. Anteckna testresultatet före och efter att du flyttade kontrollen i 4A.

## Valfri fördjupning

Vad gav domänregeln för `1.5` och `True` före och efter ändringen? Varför räckte en typangivelse eller `isinstance(value, int)` inte som kontroll? Vad visade servicetestet om tillståndet efter avslaget?

## Eget kursprojekt

Ange ett fall som du vill testa i din egen kod. Beskriv vad du förväntar dig och vilken kontroll som kan avslöja ett fel. Om fallet sparar något, ange vad en ny session ska läsa tillbaka från din separata MySQL-testdatabas.

