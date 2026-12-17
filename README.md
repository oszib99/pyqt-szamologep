# PyQt6 Számológép

Alkalmazásfejlesztés beadandó feladat: asztali grafikus számológép Python és PyQt6 használatával.

## Előnézet

![PyQt6 Számológép](screenshot.png)

## Funkciók

- Alapműveletek (`+`, `-`, `×`, `÷`) és zárójelezés a matematikai műveleti sorrend betartásával
- Biztonságos kifejezés-kiértékelés a beépített `ast` modullal (`eval()` nélkül)
- Hibakezelés nullával való osztás és hibás kifejezések esetén
- Billentyűzet-támogatás (`0–9`, műveleti jelek, `Enter`, `Backspace`, `Esc`)
- Egyedi sötét módú megjelenés Qt Style Sheets (QSS) segítségével

## Projektfelépítés

| Fájl | Feladat |
| :--- | :--- |
| `main.py` | A PyQt6 grafikus felület, eseménykezelés és QSS stíluslap |
| `calculator_logic.py` | A felülettől elválasztott, AST-alapú matematikai kiértékelő modul |
| `requirements.txt` | A futtatáshoz szükséges külső függőségek (`PyQt6`) |

## Telepítés és futtatás

1. Repositórium klónozása:
   ```bash
   git clone [https://github.com/oszib.99/pyqt-szamologep.git](https://github.com/oszib.99/pyqt-szamologep.git)
   cd pyqt-szamologep
   ```

2. Virtuális környezet létrehozása és aktiválása:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. Függőségek telepítése:
   ```bash
   pip install -r requirements.txt
   ```

4. Alkalmazás indítása:
   ```bash
   python main.py
   ```

## Felhasznált technológiák

- Python 3
- PyQt6
- Git és GitHub# pyqt-szamologep