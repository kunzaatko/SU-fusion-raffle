# Skript na Generování Prodejních Kartiček do Tomboly

Spuštěním se vygenerují výherní kartičky, kartičky do hlavní části tomboly na slosování hlavních cen a nevýherní
kartičky.

## Prerekvizity
- [`tectonic`](https://github.com/tectonic-typesetting/tectonic) - pro kompilaci $\LaTeX$u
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


