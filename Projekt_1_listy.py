import tkinter as tk
from tkinter import ttk, messagebox


def zatwierdz():
    wybrana_struktura = combo_struktury.get()
    wpisany_tekst = entry_liczba.get()

    try:
        liczba = int(wpisany_tekst)
        messagebox.showinfo(
            "Wynik", f"Wybrano: {wybrana_struktura}\nLiczba całkowita: {liczba}"
        )
    except ValueError:
        messagebox.showerror("Błąd", "Wpisz poprawną liczbę całkowitą!")


def waliduj_liczbe(nowa_wartosc):
    # Pozwala na puste pole (podczas kasowania) lub sam znak minus na początku
    if nowa_wartosc in ("", "-"):
        return True
    try:
        int(nowa_wartosc)
        return True
    except ValueError:
        return False


# Główne okno aplikacji
okno = tk.Tk()
okno.title("Wybór struktury danych")
okno.geometry('600x400+50+20')
okno.resizable(False, False)

# 1. Lista rozwijana (6 struktur)
tk.Label(okno, text="Wybierz strukturę danych:").pack(pady=(15, 5))

struktury = [
    "Węzeł",
    "Lista jednokierunkowa",
    "Lista dwukierunkowa",
    "Listy cykliczne",
    "Kolejka FIFO",
    "Stos LIFO",
]

combo_struktury = ttk.Combobox(
    okno, values=struktury, state="readonly", width=25
)
combo_struktury.current(0)  # Domyślnie zaznaczona pierwsza pozycja
combo_struktury.pack(pady=5)

# 2. Pole do wpisania liczby całkowitej (z walidacją na żywo)
tk.Label(okno, text="Wpisz liczbę całkowitą:").pack(pady=(15, 5))

vcmd = (okno.register(waliduj_liczbe), "%P")
entry_liczba = tk.Entry(
    okno, validate="key", validatecommand=vcmd, width=28, justify="center"
)
entry_liczba.pack(pady=5)

# Przycisk testowy do odczytu danych
btn_zatwierdz = tk.Button(okno, text="Zatwierdź", command=zatwierdz, width=15)
btn_zatwierdz.pack(pady=20)

okno.mainloop()
