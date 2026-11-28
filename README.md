# Osobní finanční dashboard

Semestrální práce z předmětu Objektově orientované programování (ČVUT FS). Cílem projektu je desktopová aplikace s grafickým uživatelským rozhraním pro evidenci, správu a vizuální analýzu osobních příjmů a výdajů.

## Hlavní funkce a využité principy OOP
* **Dědičnost a polymorfismus:** Obecná rodičovská třída `Transakce` definuje společné rozhraní a validaci vstupů. Odvozené třídy `Prijem` a `Vydaj` přepisují polymorfní metodu `ziskej_hodnotu()` (příjmy vracejí kladnou hodnotu, výdaje zápornou).
* **Zapouzdření:** Interní atributy (`_castka`, `_transakce`) jsou chráněny proti přímému přepsání zvenčí a jsou zpřístupněny pouze přes `@property` a bezpečné metody třídy `SpravceRozpoctu`.
* **Oddělení logiky a prezentace:** Výpočty, filtrování a práce se soubory jsou plně odděleny od grafického rozhraní.
* **Vizualizace a filtrace:** Možnost filtrovat transakce po jednotlivých měsících a dynamicky vykreslovat koláčový graf výdajů podle kategorií i sloupcový graf měsíčního porovnání příjmů a výdajů.

## Navigace v projektu (struktura souborů)
* `main.py` – hlavní vstupní bod aplikace, který inicializuje správce rozpočtu a propojuje ho s grafickým oknem.
* `logika.py` – aplikační logika obsahující třídy `Transakce`, `Prijem`, `Vydaj` a řídící třídu `SpravceRozpoctu` (výpočty, filtrování a ukládání dat do JSON).
* `gui.py` – grafické uživatelské rozhraní (`FinancniDashboard`) postavené na knihovně `tkinter` s integrovanými grafy (`matplotlib`) a kalendářem (`tkcalendar`).
* `test_app.py` – sada jednotkových testů (`unittest`) ověřujících výpočet zůstatku, validaci vstupů, filtrování i ukládání do souboru.
* `finance_data.json` – lokální datový soubor s uloženými transakcemi (vytvoří se automaticky při přidání prvního záznamu, není verzován v Gitu).

## Požadavky a instalace
Aplikace vyžaduje **Python 3.10+** externí knihovnu (`matplotlib` pro grafy). Knihovnu nainstalujete v terminálu příkazem:

```bash
pip install matplotlib
```

## Spuštění aplikace a testů
**Spuštění grafické aplikace:**
```bash
python main.py
```

**Spuštění automatických jednotkových testů:**
```bash
python test_app.py
```
