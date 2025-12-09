# Skript na Generování Prodejních Kartiček do Tomboly

Spuštěním se vygenerují výherní kartičky, kartičky do hlavní části tomboly na slosování hlavních cen a nevýherní
kartičky.

## Prerekvizity
- `git`
- [`tectonic`](https://github.com/tectonic-typesetting/tectonic) - pro kompilaci LaTeXu
- [`uv`](https://github.com/astral-sh/uv) - spouštění skriptu a python environment

## Instalace a spuštění
```bash
git clone https://github.com/kunzaatko/SU-fusion-raffle
cd SU-fusion-raffle
uv run gen-raffle-cards.py # + zadat počet kartiček výherních, hlavních a celkově
```
Výstup je `cards.pdf` kde jsou vygenerované kartičky.

## Změny výstupu
 - `raffle-rear.pdf` - Zadní obrázek na kartičce. Měl by mít správnou velikost.
 - `raffle.cfg` - Nastavení velikostí kartiček a počet kartiček na stránku.
 - `losing-card-phrases.txt` - Fráze které se náhodně přidávají na nevýherní kartičky. Každá fráze na jednu řádku.

<p align="center">
    <img src="https://github.com/user-attachments/assets/3bf7d025-fead-40b9-9c22-e270cc708452" alt="Showcase GIF" style="width: 80%">
</p>
