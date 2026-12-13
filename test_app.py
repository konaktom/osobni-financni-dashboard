import os
import unittest
from logika import Prijem, Vydaj, SpravceRozpoctu


class TestSpravceRozpoctu(unittest.TestCase):
    """Sada jednotkových testů ověřujících jádro aplikace v logika.py."""

    def setUp(self) -> None:
        """Příprava čistého prostředí před spuštěním každého jednotlivého testu."""
        self.testovaci_soubor = "test_data.json"
        if os.path.exists(self.testovaci_soubor):
            os.remove(self.testovaci_soubor)
        self.spravce = SpravceRozpoctu(soubor_data=self.testovaci_soubor)

    def tearDown(self) -> None:
        """Úklid dočasného testovacího souboru po dokončení každého testu."""
        if os.path.exists(self.testovaci_soubor):
            os.remove(self.testovaci_soubor)

    def test_polymorfismus_a_zustatek(self) -> None:
        """Ověří, že příjmy se přičítají a výdaje odečítají (polymorfismus)."""
        self.spravce.pridej_transakci(Prijem(25000, "Výplata", "Mzda", "2026-11-10"))
        self.spravce.pridej_transakci(Vydaj(1500, "Jídlo", "Nákup", "2026-11-12"))
        self.spravce.pridej_transakci(Vydaj(8500, "Bydlení", "Nájem", "2026-11-15"))

        self.assertEqual(self.spravce.celkovy_zustatek(), 15000.0)

    def test_zapouzdreni_a_validace_vstupu(self) -> None:
        """Ověří ochranu proti neplatným údajům, normalizaci data a nemožnost přepsat částku zvenčí."""
        # Záporná nebo nulová částka musí vyhodit ValueError
        with self.assertRaises(ValueError):
            Vydaj(-500, "Jídlo", "Chybná částka")
        with self.assertRaises(ValueError):
            Prijem(0, "Výplata", "Nulový příjem")

        # Prázdná kategorie musí vyhodit ValueError
        with self.assertRaises(ValueError):
            Vydaj(200, "   ", "Chybějící kategorie")

        # Špatný formát data musí vyhodit ValueError
        with self.assertRaises(ValueError):
            Vydaj(200, "Jídlo", "Špatné datum", "15.11.2026")

        # Jednomístný měsíc/den se automaticky sjednotí na formát RRRR-MM-DD
        t_datum = Vydaj(200, "Jídlo", "Oběd", "2026-9-5")
        self.assertEqual(t_datum.datum, "2026-09-05")

        # Zapouzdření: atribut castka je pouze pro čtení (@property), zápis musí selhat
        transakce = Vydaj(300, "Doprava", "Lístek")
        with self.assertRaises(AttributeError):
            transakce.castka = 9999

    def test_filtrovani_podle_mesice(self) -> None:
        """Ověří výběr dostupných měsíců a filtrování transakcí za konkrétní měsíc."""
        self.spravce.pridej_transakci(Prijem(20000, "Výplata", "Říjen", "2026-10-10"))
        self.spravce.pridej_transakci(Vydaj(1200, "Jídlo", "Večeře", "2026-11-05"))
        self.spravce.pridej_transakci(Vydaj(800, "Doprava", "Benzín", "2026-11-20"))

        self.assertEqual(self.spravce.ziskej_dostupne_mesice(), ["2026-11", "2026-10"])
        self.assertEqual(len(self.spravce.filtruj_podle_mesice("2026-11")), 2)
        self.assertEqual(len(self.spravce.filtruj_podle_mesice("Vše")), 3)

    def test_vypocty_pro_grafy(self) -> None:
        """Ověří agregaci dat pro koláčový graf kategorií i měsíční sloupcový graf."""
        self.spravce.pridej_transakci(Prijem(30000, "Výplata", "Mzda", "2026-11-01"))
        self.spravce.pridej_transakci(Vydaj(1000, "Jídlo", "Oběd 1", "2026-11-02"))
        self.spravce.pridej_transakci(Vydaj(500, "Jídlo", "Oběd 2", "2026-11-03"))
        self.spravce.pridej_transakci(Vydaj(2000, "Zábava", "Kino", "2026-11-04"))

        # Podklad pro koláčový graf (kategorie v listopadu)
        kategorie = self.spravce.vydaje_podle_kategorii("2026-11")
        self.assertEqual(kategorie, {"Jídlo": 1500.0, "Zábava": 2000.0})

        # Podklad pro sloupcový graf (porovnání měsíců)
        prehled = self.spravce.mesicni_prehled()
        self.assertEqual(prehled["2026-11"], {"prijmy": 30000.0, "vydaje": 3500.0})

    def test_ukladani_a_nacitani_json(self) -> None:
        """Ověří trvalé uložení do souboru JSON a následnou rekonstrukci objektů."""
        self.spravce.pridej_transakci(Prijem(10000, "Brigáda", "Projekt", "2026-11-15"))
        self.spravce.pridej_transakci(Vydaj(2500, "Oblečení", "Bunda", "2026-11-16"))

        # Vytvoříme novou instanci správce nad stejným souborem (simulace restartu programu)
        novy_spravce = SpravceRozpoctu(soubor_data=self.testovaci_soubor)
        self.assertEqual(novy_spravce.celkovy_zustatek(), 7500.0)
        nactene = novy_spravce.filtruj_podle_mesice("Vše")
        self.assertIsInstance(nactene[0], Prijem)
        self.assertIsInstance(nactene[1], Vydaj)

if __name__ == "__main__":
    unittest.main()