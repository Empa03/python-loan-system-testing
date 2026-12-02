# Dag 10 – Testa ett lån med pytest

Arbeta i **samma projektmapp under båda delarna**. Gör del 1 efter presentation 1. Stanna vid **STOPP** och fortsätt med del 2 efter presentation 2.

Biblioteket tillåter högst ett aktivt lån per exemplar. Lånetiden ska vara ett positivt heltal. I del 1 prövar du när lånetidsregeln ska godkänna eller avvisa ett värde. Startkoden har avsiktligt ofullständig typvalidering för fördjupningen i del 2.

| När | Du tränar | När du kan gå vidare |
| --- | --- | --- |
| [Del 1](#del-1-kodkvalitet-och-enhetstest) | Skriv tester med Arrange, Act, Assert. Pröva gränsen mellan 0 och 1 dag. | Båda egna domäntesterna passerar. Gå till STOPP. |
| [Del 2](#del-2-servicetest-och-databasintegration) | Testa ett avslag, läs tillbaka ett lån och flytta en regel. | Alla obligatoriska tester passerar igen efter refaktoreringen. |

**Om du fastnar.** Försök först själv. Öppna Hjälp 1 och fortsätt med nästa nivå när du behöver mer stöd. Har du tittat på lösningsstödet, skriv testet med egna ord, kör om det och förklara vad resultatet visar.

## Kom igång

Kör från mappen där `requirements.txt` ligger. Du behöver Python 3.11 eller senare.

**Windows med Git Bash**

```bash
python --version
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python -m pytest -v
```

<details>
<summary>Windows med PowerShell</summary>

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -v
```

Använd `.\.venv\Scripts\python.exe` i stället för `python` i resten av instruktionen när du kör i PowerShell.

</details>

<details>
<summary>macOS och Linux</summary>

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -v
```

</details>

**Läs resultatet.** Med startpaketet ska du få `6 passed, 5 skipped`. De sex färdiga testerna körs. De fem uppgifterna med `pytest.skip(...)` hoppas över tills du fyllt i dem.

| Resultat | Vad det betyder |
| --- | --- |
| `PASSED` | Testet kördes och dess kontroller stämde. |
| `FAILED` | Läs var i testet felet uppstod. Vid ett `AssertionError` kan du jämföra svaret med det testet väntade sig. |
| `SKIPPED` | Testet hoppades över. En överhoppad uppgift ger ännu ingen kontroll av beteendet. |

Om pytest samlar in noll tester, kontrollera att du står i labbmappen och att testfilen har sparats. Om en modul saknas, installera beroendena med samma Python som kör testerna.

<details>
<summary>Hjälp 1 – Tankestöd</summary>

Kan terminalen se mappen där `requirements.txt` ligger? Använder installationen och testkörningen samma Python?

</details>

<details>
<summary>Hjälp 2 – Nästa konkreta steg</summary>

Hitta `requirements.txt` i VS Codes utforskare. Öppna terminalen där. Kör `python -m pip --version` och kontrollera att sökvägen pekar in i `.venv`. Använd PowerShell-kommandot ovan om du kör med den direkta sökvägen till Python.

</details>

<details>
<summary>Hjälp 3 – Kodstöd</summary>

Fyll i filnamnet på TODO-raden från mappen du står i. I PowerShell byter du `python` mot `.\.venv\Scripts\python.exe`.

```bash
python --version
python -m pip --version
python -m pip install -r FILNAMN  # TODO: Ange namnet på labbets beroendefil.
```

</details>

<details>
<summary>Hjälp 4 – Visa lösningsstöd</summary>

Öppna labbmappen i terminalen och följ installationsblocket för ditt skal. Kör sedan `python -m pytest -v` med samma Python som du använde för pip. Om versionskontrollen inte hittar Python, kontrollera att Python 3.11 eller senare är installerat. På macOS och Linux använder du `python3` före aktivering. Vid `No module named pytest` eller `sqlalchemy` installerar du beroendena på nytt med just den Python-tolken. Vid `collected 0 items` kontrollerar du mappen och att testfilerna finns där. De färdiga uppgifterna ska ge **6 passed, 5 skipped** från orört startpaket. `PASSED` visar att kontrollen kördes och stämde. `SKIPPED` markerar en uppgift som återstår. Vid `FAILED` läser du testets namn och raden där utfallet avvek.

</details>

## Del 1. Kodkvalitet och enhetstest

### 1A. Läs ett komplett test och fånga ett gränsfel

Pytest hittar de vanliga Pythonfunktionerna som börjar med `test_` i labbets testfiler. Öppna [test_domain.py](test_domain.py) och läs `test_zero_days_are_rejected()` från presentation 1, bild 4.

- **Arrange** förbereder indata eller startläge. Välj ett värde och skriv ner vad regeln ska svara.
- **Act** kör operationen en gång och sparar svaret.
- **Assert** jämför svaret med din förväntan. `assert` följt av ett villkor får testet att falla om villkoret är falskt.

Kör bara domäntesterna när du arbetar med lånetidsregeln. Den andra raden är ett sätt att välja ut nolltestet när du vill läsa just det resultatet.

```bash
python -m pytest -v test_domain.py
python -m pytest -v test_domain.py -k zero_days_are_rejected
```

1. Förutsäg vilka färdiga tester som påverkas om noll dagar blir tillåtet.
2. Ändra tillfälligt `days > 0` till `days >= 0` i [domain.py](domain.py). Kör kommandot för hela testfilen. Titta efter namnet på det test som föll. Läs vilket värde funktionen faktiskt gav och vilket värde testet väntade sig.
3. Återställ `days > 0` i `domain.py` och kör samma kommando. Nolltestet ska passera igen. Behåll testets ursprungliga förväntan.

<details>
<summary>Hjälp 1 – Tankestöd</summary>

Vilket heltal ligger på själva gränsen mellan att avvisas och börja tillåtas när jämförelsen ändras från `>` till `>=`?

</details>

<details>
<summary>Hjälp 2 – Nästa konkreta steg</summary>

Hitta `is_valid_loan_days()` i `domain.py`. Läs indata i `test_zero_days_are_rejected()` i `test_domain.py` och jämför med indata i de andra färdiga testerna. Förutsäg om varje test kommer att ändras innan du sparar kodändringen.

</details>

<details>
<summary>Hjälp 3 – Kodstöd</summary>

Ändra bara jämförelsen på returraden i `is_valid_loan_days()`. Låt nolltestet behålla sitt väntade svar.

```python
return days is not None and days > 0  # TODO: Temporarily allow zero.
```

</details>

<details>
<summary>Hjälp 4 – Visa lösningsstöd</summary>

Byt `days > 0` till `days >= 0` i `domain.py` och kör `python -m pytest -v test_domain.py`. **Här väntar du dig ett rött test.** `test_zero_days_are_rejected` får `True` för `0` och väntar sig `False`. `-1` är fortfarande mindre än noll och avvisas även med `>= 0`. Återställ till `days > 0`, spara och kör samma kommando. Nolltestet ska passera igen.

</details>

### 1B. Fyll i två nya enhetstester

Arbeta i de två ofärdiga funktionerna i [test_domain.py](test_domain.py). De har samma tre rubriker som mallen på presentation 1, bild 5. I labbet markerar `pytest.skip(...)` vilka uppgifter som väntar på att fyllas i.

| Test att fylla i | Vad ditt test ska visa |
| --- | --- |
| `test_one_day_is_accepted()` | Det minsta giltiga antalet dagar godkänns. |
| `test_missing_days_are_rejected()` | `None` signalerar att ett värde saknas. Regeln ska avvisa det. |

Skriv en rad under varje rubrik i uppgiften. **Ta bort `pytest.skip(...)` när du har lagt in din kontroll.** En borttagen skip utan en kontroll kan ge ett grönt test utan att du har prövat förväntan.

**Ledtråd.** Använd samma funktion som i nolltestet. Jämför dess svar med det booleska värde som verksamhetsregeln kräver. Typangivelsen `int | None` beskriver vilken indata funktionen väntar sig och `-> bool` beskriver dess förväntade svar. Python kontrollerar normalt inte typangivelser vid ett anrop.

#### Hjälp för gränsfallet 1 dag

<details>
<summary>Hjälp 1 – Tankestöd</summary>

Vilket svar ska den minsta tillåtna lånetiden ge?

</details>

<details>
<summary>Hjälp 2 – Nästa konkreta steg</summary>

Öppna `test_one_day_is_accepted()` i `test_domain.py`. Välj ett heltal i Arrange och använd nolltestets anrop som förebild för Act. Välj sedan vilket booleskt svar Assert ska kontrollera.

</details>

<details>
<summary>Hjälp 3 – Kodstöd</summary>

Fyll i anropet och jämförelsen. Låt `pytest.skip(...)` ligga kvar tills testet har en riktig kontroll.

```python
def test_one_day_is_accepted():
    pytest.skip("Complete the test")  # TODO: Remove when the assertion is ready.

    # Arrange
    days = 1

    # Act
    result = ...  # TODO: Call the rule with days.

    # Assert
    # TODO: Add an assertion for the expected result.
```

</details>

<details>
<summary>Hjälp 4 – Visa lösningsstöd</summary>

Ersätt bara `test_one_day_is_accepted()` med exemplet nedan. `is_valid_loan_days` är redan importerad i testfilen.

```python
def test_one_day_is_accepted():
    # Arrange
    days = 1

    # Act
    result = is_valid_loan_days(days)

    # Assert
    assert result is True
```

`assert` jämför utfallet med verksamhetsregelns krav på minsta giltiga lånetid. Kör `python -m pytest -v test_domain.py -k one_day_is_accepted`. Raden för testet ska visa `PASSED`.

</details>

#### Hjälp för saknad lånetid

<details>
<summary>Hjälp 1 – Tankestöd</summary>

Hur anger du i Python att inget värde har skickats in? Vilket svar ska regeln ge i det fallet?

</details>

<details>
<summary>Hjälp 2 – Nästa konkreta steg</summary>

Öppna `test_missing_days_are_rejected()`. Förbered `None` som indata. Kör regeln med värdet och kontrollera samma väntade svar som i nolltestet.

</details>

<details>
<summary>Hjälp 3 – Kodstöd</summary>

Behåll indraget under `def`. Fyll i värdet under Arrange och lägg till kontrollen under Assert. Anropet under Act är redan ifyllt.

```python
def test_missing_days_are_rejected():
    pytest.skip("Complete the test")  # TODO: Remove when the assertion is ready.

    # Arrange
    days = ...  # TODO: Use the value for missing input.

    # Act
    result = is_valid_loan_days(days)

    # Assert
    # TODO: Add an assertion for the expected result.
```

</details>

<details>
<summary>Hjälp 4 – Visa lösningsstöd</summary>

Ersätt bara `test_missing_days_are_rejected()`. `None` gör att testet prövar saknad indata och `assert` kontrollerar avslaget.

```python
def test_missing_days_are_rejected():
    # Arrange
    days = None

    # Act
    result = is_valid_loan_days(days)

    # Assert
    assert result is False
```

Kör `python -m pytest -v test_domain.py -k missing_days_are_rejected`. Testet ska visa `PASSED`.

</details>

### STOPP – invänta presentation 2

- Kör `python -m pytest -v test_domain.py`. Båda egenhändigt ifyllda testerna ska visa `PASSED` och ingen uppgift i testfilen ska vara överhoppad.
- Kontrollera att regeln använder `days > 0` igen.
- Fyll i [del 1 av reflektionen](REFLECTION.md#del-1). Förklara vilket test som blev rött och varför du kan pröva regeln direkt genom att skicka in ett värde.

Fortsätt i samma mapp efter presentation 2.

<details>
<summary>Stöd vid STOPP</summary>

Kör domäntesterna igen om någon rad visar `SKIPPED`. Öppna den namngivna funktionen, kontrollera att den har en `assert` och ta sedan bort dess `pytest.skip(...)`. Om nolltestet fortfarande faller, kontrollera att `domain.py` använder `> 0` igen. Utgå från din egen testutskrift när du fyller i reflektionen.

</details>

## Del 2. Servicetest och databasintegration

Låntagare 1 lånar exemplar 10 i 14 dagar. Låntagare 2 försöker sedan låna samma exemplar i 7 dagar. Det andra försöket ska avvisas, och det första lånet ska finnas kvar med samma värden.

### 2. Pröva ett servicebeslut med en fake

Börja i [test_loan_service.py](test_loan_service.py). `FakeRepository` använder en lista för att lagra lån. Den har samma metoder som `LoanRepository` i [loan_repository.py](loan_repository.py), där databasåtkomsten sker. Tuplerna i listan har ordningen låntagare, exemplar och antal dagar.

När du skriver `LoanService(FakeRepository())` skapar testet det repository som servicen ska använda och skickar in det. Det kallas **dependency injection**. Du styr startläget och kan läsa listan efteråt. Det här är ett enhetstest av servicen.

1. Läs de två färdiga servicetesterna. Det andra förväntar sig ett `ValueError` för ett upptaget exemplar och jämför hela listan efter avslaget. `match=` kontrollerar även att en del av felmeddelandet matchar.
2. Fyll i `test_zero_days_are_rejected_without_recording_loan()`. Uppgiften har redan en ny, tom fake och en service. Försök låna ett ledigt exemplar i noll dagar. Sätt bara anropet som förväntas ge fel i blocket med `pytest.raises(ValueError)`. Lägg kontrollen av listan efter blocket.
3. Ta bort uppgiftens `pytest.skip(...)` och kör `python -m pytest -v test_loan_service.py`.

**Kontroll.** Det nya testet ska passera eftersom servicen ger väntat fel och listan fortfarande är tom. Genom att börja med en tom lista prövar du lånetiden och kan se om servicen ändå hann lägga till något.

<details>
<summary>Hjälp 1 – Tankestöd</summary>

Hur gör du startläget sådant att det är lånetiden som avgör avslaget? Vad vill du kunna säga om listan efteråt?

</details>

<details>
<summary>Hjälp 2 – Nästa konkreta steg</summary>

I `test_zero_days_are_rejected_without_recording_loan()` finns en ny, tom fake och en `service`. Använd dem. Jämför med det färdiga servicetestet ovanför och leta efter indraget där kontrollen av listan sker.

</details>

<details>
<summary>Hjälp 3 – Kodstöd</summary>

Behåll startläget i testfunktionen. Lägg skip-raden före de ofärdiga stegen medan du fyller i dem.

```python
    pytest.skip("Complete both checks")  # TODO: Remove when both checks are ready.

    # Act
    with pytest.raises(ValueError):
        ...  # TODO: Attempt a zero-day loan.

    # Assert
    # TODO: Compare the full list after the block.
```

</details>

<details>
<summary>Hjälp 4 – Visa lösningsstöd</summary>

Fyll i uppgiften i `test_loan_service.py` med testet nedan. Hjälpklassen och importerna finns redan i filen.

```python
def test_zero_days_are_rejected_without_recording_loan():
    # Arrange
    repository = FakeRepository()
    service = LoanService(repository)

    # Act
    with pytest.raises(ValueError):
        service.borrow_item(borrower_id=1, item_id=10, loan_days=0)

    # Assert
    assert repository.loans == []
```

När undantaget kastas avbryts koden inne i `with`-blocket. Därför ligger `assert` efter blocket, med samma indrag som `with`. Undantaget visar att lånet avvisades. Listan visar att avslaget lämnade den tom. Kör `python -m pytest -v test_loan_service.py`. Det nya testet ska visa `PASSED`.

</details>

### 3. Kontrollera vad som finns kvar i SQLite

Öppna [test_loan_integration.py](test_loan_integration.py). Den färdiga fixturen `engine` förbereder varje integrationstest. Pytest ger varje test en egen temporär mapp via `tmp_path`. Fixturen skapar en tom tabell i en SQLite-fil och frigör anslutningspoolen med `dispose()` efter testet. Lånelabbet körs utan MySQL-server, databaslösenord eller projektdata.

I [database.py](database.py) öppnar `borrow_item_in_database()` en skrivsession och en transaktion för låneförsöket. Den ger sessionen till `LoanRepository` och repositoryt till `LoanService`. Använd samma `engine` för skrivningen och den nya läsningen så att båda arbetar mot samma testfil.

| Begrepp | Vad som händer i låneflödet |
| --- | --- |
| Session | SQLAlchemys arbetsyta för att hantera objekt och läsa från eller skriva till databasen. |
| `add` | Registrerar ett objekt för skrivning i sessionen. |
| Flush | Skickar väntande ändringar som SQL inom transaktionen. |
| Commit | Bekräftar ändringarna. SQLAlchemy skickar först eventuella väntande ändringar. |
| Rollback | Rullar tillbaka ändringar i transaktionen när ett undantag lämnar transaktionsblocket. |

`session.begin()` ger commit när blocket avslutas normalt och rollback om ett undantag lämnar det. Ett ensamt `with Session(...)` stänger sessionen när blocket tar slut. Skrivflödet här behöver transaktionsblocket för att ändringen ska sparas.

#### 3A. Ett godkänt lån går att läsa

Fyll i `test_saved_loan_can_be_read_in_a_new_session()`. Skrivningen och uppslaget är redan ifyllda.

1. Kontrollera att uppslaget gav en rad **innan** du läser fälten. Kontrollera därefter låntagare 1, exemplar 10 och 14 dagar med attributen `borrower_id`, `item_id` och `loan_days`. Håll kontrollerna inne i lässessionen.
2. Ta bort `pytest.skip(...)` och kör `python -m pytest -v test_loan_integration.py`. Återläsningstestet ska passera.
3. Ta tillfälligt bort `, session.begin()` från `with`-raden i `borrow_item_in_database()`. Förutsäg vad det nya uppslaget hittar. Kör `python -m pytest -v test_loan_integration.py -k saved_loan` och läs vilket påstående som faller.
4. **Återställ `, session.begin()` och kör integrationstestfilen igen.** Gå vidare när återläsningstestet passerar. Anteckna vad den nya sessionen såg före och efter återställningen.

<details>
<summary>Hjälp 1 – Tankestöd</summary>

Vad ska gå att läsa efter att skrivfunktionen är klar? Vad behöver du veta innan du försöker läsa ett attribut på raden?

</details>

<details>
<summary>Hjälp 2 – Nästa konkreta steg</summary>

Hitta `test_saved_loan_can_be_read_in_a_new_session()`. Skrivningen och uppslaget är redan på plats. Använd fixturens `engine` i båda stegen, så att den nya lässessionen öppnar samma SQLite-fil. Lägg kontrollerna med samma indrag som uppslaget.

</details>

<details>
<summary>Hjälp 3 – Kodstöd</summary>

Låt `pytest.skip(...)` ligga först medan du fyller i jämförelserna. `assert loan is not None` ska komma före attributkontrollerna.

```python
def test_saved_loan_can_be_read_in_a_new_session(engine):
    pytest.skip("Complete the readback assertions")

    borrow_item_in_database(engine, 1, 10, 14)
    with Session(engine) as session:
        loan = session.get(ActiveLoan, 10)
        assert loan is not None
        # TODO: Compare borrower_id, item_id and loan_days.
```

</details>

<details>
<summary>Hjälp 4 – Visa lösningsstöd</summary>

Ersätt uppgiftens funktion med koden nedan. `Session`, `ActiveLoan` och `borrow_item_in_database` är redan importerade i testfilen.

```python
def test_saved_loan_can_be_read_in_a_new_session(engine):
    borrow_item_in_database(engine, 1, 10, 14)
    with Session(engine) as session:
        loan = session.get(ActiveLoan, 10)
        assert loan is not None
        assert loan.borrower_id == 1
        assert loan.item_id == 10
        assert loan.loan_days == 14
```

Kör `python -m pytest -v test_loan_integration.py -k saved_loan`. Testet ska passera. Uppslaget sker i en ny session och existenskontrollen ger ett tydligt testfel om raden saknas.

**Tillfälligt experiment.** Ändra `with Session(engine) as session, session.begin():` till `with Session(engine) as session:` i `borrow_item_in_database()` i `database.py`. Kör samma kommando. Nu förväntas `assert loan is not None` falla, eftersom den nya sessionen får `None` när skrivningen avslutas utan commit.

**Återställ.** Sätt tillbaka exakt `with Session(engine) as session, session.begin():`, spara och kör testet igen. Det ska passera före 3B. Om raden fortfarande saknas, dubbelkolla att du återställde skrivfunktionen i `database.py` och att testet använder `engine` både i funktionsanropet och i den nya lässessionen.

</details>

#### 3B. Det avvisade lånet lämnar den första raden kvar

Fyll i `test_rejected_second_loan_preserves_the_original_row()`. Det första lånet och frågan som läser alla rader är redan ifyllda.

1. Anropa skrivfunktionen för låntagare 2, exemplar 10 och 7 dagar. Lägg bara detta andra anrop i blocket som förväntar sig `ValueError`. Båda lånetiderna är giltiga. Det andra lånet nekas eftersom exemplaret redan är upptaget.
2. I den nya lässessionen kontrollerar du först att listan innehåller exakt en rad. Lägg sedan till kontroller av låntagare, exemplar och lånetid så att testet visar att raden fortfarande innehåller värdena från det första lånet.
3. Ta bort uppgiftens `pytest.skip(...)`. Kör först `python -m pytest -v test_loan_integration.py` och sedan `python -m pytest -v`.

**Kontroll.** Förklara hur du upptäcker både en extra rad och en ändring av det ursprungliga lånet. Testet gäller två försök i följd. Samtidiga försök kräver egna kontroller.

<details>
<summary>Hjälp 1 – Tankestöd</summary>

Vilket utfall behöver du observera direkt vid det andra försöket? Vad ska den nya lässessionen visa efteråt?

</details>

<details>
<summary>Hjälp 2 – Nästa konkreta steg</summary>

I `test_rejected_second_loan_preserves_the_original_row()` finns det första anropet redan före läsningen. Lägg det andra anropet mellan det första lånet och lässessionen. Använd samma `engine`. Du behöver först veta hur många rader uppslaget läser och sedan jämföra värdena.

</details>

<details>
<summary>Hjälp 3 – Kodstöd</summary>

Fyll i raderna märkta `# TODO`. Kontrollera antalet innan du läser första radens attribut. Ta bort `pytest.skip(...)` när båda kontrollerna finns.

```python
def test_rejected_second_loan_preserves_the_original_row(engine):
    pytest.skip("Complete the rejected attempt and the state assertions")
    borrow_item_in_database(engine, 1, 10, 14)

    with pytest.raises(ValueError):
        ...  # TODO: Attempt the second loan.

    with Session(engine) as session:
        loans = session.scalars(select(ActiveLoan)).all()
        assert len(loans) == ...  # TODO: Expect the correct row count.
        # TODO: Compare the original loan's fields.
```

</details>

<details>
<summary>Hjälp 4 – Visa lösningsstöd</summary>

Ersätt uppgiftens funktion i `test_loan_integration.py`. `pytest` och `select` finns redan bland importerna.

```python
def test_rejected_second_loan_preserves_the_original_row(engine):
    borrow_item_in_database(engine, 1, 10, 14)

    with pytest.raises(ValueError):
        borrow_item_in_database(engine, 2, 10, 7)

    with Session(engine) as session:
        loans = session.scalars(select(ActiveLoan)).all()
        assert len(loans) == 1
        loan = loans[0]
        assert loan.borrower_id == 1
        assert loan.item_id == 10
        assert loan.loan_days == 14
```

Placera bara andra lånet i undantagsblocket så att testet visar vilket försök som avvisas. Den nya lässessionen räknar alla rader och kontrollerar att den enda raden innehåller första lånets värden. Kör `python -m pytest -v test_loan_integration.py`. De tre integrationstesterna ska passera efter 3A och 3B.

</details>

### 4A. Samla regeln och bevara beteendet

1. Kör `python -m pytest -v` och anteckna resultatet före ändringen. Alla obligatoriska uppgifter ska nu passera.
2. Använd den befintliga lånetidsregeln från `domain.py` i `LoanService.borrow_item()`. Låt domänen äga jämförelsen. Behåll de befintliga felmeddelandena, ordningen på kontrollerna och övrigt beteende. Vänta med att skärpa regeln till den valfria fördjupningen.
3. Kör hela sviten igen. Peka ut var den gemensamma regeln nu finns och förklara vad servicetestet med noll dagar visar efter flytten.

<details>
<summary>Hjälp 1 – Tankestöd</summary>

Vilken kontroll av antal dagar finns på två ställen? Vilken av de två delarna har som uppgift att avgöra om en lånetid är giltig?

</details>

<details>
<summary>Hjälp 2 – Nästa konkreta steg</summary>

Jämför `loan_days is None or loan_days <= 0` i `LoanService.borrow_item()` med `is_valid_loan_days()` i `domain.py`. Hitta också importen för `can_borrow` överst i `loan_service.py`. Vid ett ogiltigt svar ska servicen fortfarande kasta sitt befintliga `ValueError` före uppslaget av exemplaret.

</details>

<details>
<summary>Hjälp 3 – Kodstöd</summary>

Ändra importen och villkoret för lånetid i `loan_service.py`. Låt undantaget och resten av metoden ligga kvar i samma ordning.

```python
from domain import can_borrow  # TODO: Import the shared rule as well.
```

```python
        # TODO: Reject the duration when the shared rule returns False.
        if ...:
            raise ValueError("Lånetiden måste vara minst en dag")
```

</details>

<details>
<summary>Hjälp 4 – Visa lösningsstöd</summary>

Kör `python -m pytest -v` före ändringen. Byt sedan importen överst i `loan_service.py` till den här raden.

```python
from domain import can_borrow, is_valid_loan_days
```

Byt bara lånetidsvillkoret inne i `borrow_item()`. Behåll feltexten och låt kontrollen för upptaget exemplar ligga efter lånetidskontrollen.

```python
        if not is_valid_loan_days(loan_days):
            raise ValueError("Lånetiden måste vara minst en dag")
```

Domänregeln avgör giltigheten. Servicen reagerar på ett ogiltigt värde precis där den gjorde det tidigare. Kör `python -m pytest -v` igen. Samma obligatoriska tester ska passera på båda sidor om ändringen.

</details>

### 4B. Valfri fördjupning · skärp typvalideringen

Lånetiden ska vara ett heltal. Startregeln godkänner avsiktligt `1.5` och `True`, och efter 4A använder även servicen samma regel.

1. Lägg till testfall där domänregeln ska avvisa `1.5` och `True`. Skriv också servicetester för samma värden med en tom fake. Förvänta dig ett avslag och en fortsatt tom lista.
2. Kör testerna innan du ändrar regeln och läs varför just de nya fallen faller.
3. Skärp domänregeln så att positiva heltal kan godkännas. Kör hela sviten igen. Förklara varför ändringen påverkar både domän- och servicetesterna.

**Ledtråd.** `bool` är en underklass till `int`. `isinstance(True, int)` ger därför `True`. Tänk igenom vilken typ du vill godkänna och kontrollera den innan du jämför med noll.

<details>
<summary>Hjälp 1 – Tankestöd (frivillig)</summary>

Vad kräver verksamhetsregeln, utöver att värdet är större än noll? Vad använder Python typangivelsen till när funktionen anropas?

</details>

<details>
<summary>Hjälp 2 – Nästa konkreta steg (frivillig)</summary>

Börja först när 4A passerar. Prova `isinstance(True, int)` i Python. Eftersom `bool` är en underklass till `int` behöver du en kontroll som utesluter `True`. Lägg till två fall i `test_domain.py` och två med tom fake i `test_loan_service.py`. Kör dem före regeländringen.

</details>

<details>
<summary>Hjälp 3 – Kodstöd (frivillig)</summary>

Använd de här mallarna för decimaltalet. Skriv motsvarande tester för `True` med egna funktionsnamn. Ersätt respektive skip när kontrollerna är ifyllda.

```python
def test_decimal_days_are_rejected():
    # Arrange
    days = 1.5

    # Act
    result = is_valid_loan_days(days)

    # Assert
    pytest.skip("Complete the domain assertion")  # TODO: Check rejection.
```

```python
def test_decimal_does_not_create_a_loan():
    pytest.skip("Complete the service assertions")  # TODO: Remove when ready.
    repository = FakeRepository()
    service = LoanService(repository)

    with pytest.raises(ValueError):
        ...  # TODO: Attempt a loan for 1.5 days.

    # TODO: Check the entire list after the attempt.
```

</details>

<details>
<summary>Hjälp 4 – Visa lösningsstöd (frivillig)</summary>

Lägg först till testerna nedan. Importerna finns redan i respektive fil. Lägg följande två i `test_domain.py`.

```python
def test_decimal_days_are_rejected():
    assert is_valid_loan_days(1.5) is False


def test_true_days_are_rejected():
    assert is_valid_loan_days(True) is False
```

Lägg följande två i `test_loan_service.py`.

```python
def test_decimal_does_not_create_a_loan():
    repository = FakeRepository()
    service = LoanService(repository)
    with pytest.raises(ValueError):
        service.borrow_item(1, 10, 1.5)
    assert repository.loans == []


def test_true_does_not_create_a_loan():
    repository = FakeRepository()
    service = LoanService(repository)
    with pytest.raises(ValueError):
        service.borrow_item(1, 10, True)
    assert repository.loans == []
```

Kör `python -m pytest -v`. Efter 4A förväntas de fyra nya testerna falla. Skärp sedan bara domänregeln i `domain.py`.

```python
def is_valid_loan_days(days: int | None) -> bool:
    return type(days) is int and days > 0
```

Den exakta typkontrollen avvisar både decimaltal och `True`. `and` gör att Python bara jämför med noll när typen är exakt `int`. Typangivelsen beskriver förväntad indata och typkontrollen tillämpar regeln vid körning. Kör hela sviten igen. Nya och tidigare tester ska passera.

</details>

### 5. Fortsätt i ditt kursprojekt

Välj ett verksamhetsbeslut i din egen kod. Förutsäg utfallet för ett godkänt fall, ett avslag och ett gränsfall. Skriv pytest-tester och kör `python -m pytest -v` från projektets rot. När du testar lagring i kursprojektet ska integrationstestet använda en **separat MySQL-testdatabas** med egen testdata. Dokumentera hur testdata förbereds och städas, och vad du kan läsa tillbaka efter åtgärden.

<details>
<summary>Hjälp 1 – Tankestöd</summary>

Vilket beslut i ditt projekt kan du formulera som ”givet detta startläge ska programmet ge det här utfallet”?

</details>

<details>
<summary>Hjälp 2 – Nästa konkreta steg</summary>

Välj en regel som du kan anropa direkt. Skriv tre korta rader för dig själv: ett giltigt fall, ett ogiltigt fall och ett värde vid regelns gräns. Ange förväntat utfall för varje fall. Välj ett av fallen som första test.

</details>

<details>
<summary>Hjälp 3 – Kodstöd</summary>

Använd mallen när du har valt fallet. Lägg till `import pytest` om du skapar en ny fil och ersätt skip när du har en fungerande kontroll.

```python
def test_expected_case():
    # Arrange
    # TODO: Choose the input and decide the expected outcome.

    # Act
    # TODO: Run one operation from your project.

    # Assert
    pytest.skip("Complete the assertion")  # TODO: Check the actual outcome.
```

</details>

<details>
<summary>Hjälp 4 – Visa lösningsstöd</summary>

Skriv ett enhetstest per valt fall. Mönstret nedan går att köra i **lånelabbet**. I ditt projekt hämtar du din egen regel och använder dina egna tre fall.

```python
from domain import is_valid_loan_days


def test_regular_loan_duration_is_accepted():
    # Arrange
    days = 14

    # Act
    result = is_valid_loan_days(days)

    # Assert
    assert result is True
```

Om ditt beslut också sparar data, förbered en **separat MySQL-testdatabas** i kursprojektet. Lägg in känd testdata, kör programmets skrivfunktion och kontrollera utfallet i en ny session. Kontrollera radantal eller berörda fält utifrån den regel du prövar. Städa den testdata du själv skapade. Lånelabbets SQLite-körning ger återkoppling om lånefallet och projektets MySQL-körning verifierar beteendet i projektets databasmiljö.

Kör `python -m pytest -v` från projektets rot. Kontrollera att dina testnamn syns i körningen och att varje test har ett påstående som kan falla när beteendet avviker.

</details>

Fyll i [del 2 och projektfrågan i REFLECTION.md](REFLECTION.md#del-2).

<details>
<summary>Stöd för reflektionen</summary>

Utgå från din egen testutskrift. Anteckna först vilket fall du prövade, sedan vad du väntade dig och vad du faktiskt såg. Jämför dina körningar före och efter ändringen. För projektet kan du avsluta med ett exempel på ett beteende som skulle få just ditt test att falla.

</details>
