import tkinter as tk
from logika import SpravceRozpoctu
from gui import FinancniDashboard


def main() -> None:
    """Hlavní spouštěcí funkce, která propojí aplikační logiku s grafickým rozhraním."""
    # 1. Vytvoření kořenového okna knihovny tkinter
    hlavni_okno = tk.Tk()

    # 2. Inicializace správce rozpočtu (načte existující transakce z JSON souboru)
    spravce_rozpoctu = SpravceRozpoctu(soubor_data="finance_data.json")

    # 3. Předání správce do grafického rozhraní (oddělení logiky od prezentace)
    dashboard = FinancniDashboard(root=hlavni_okno, spravce=spravce_rozpoctu)

    # 4. Spuštění hlavní událostmi řízené smyčky okna
    hlavni_okno.mainloop()


if __name__ == "__main__":
    main()
