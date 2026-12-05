# 🎮 "Find the Differences" Game

This project is a simple Find the Differences puzzle game in which the player compares two nearly identical images and clicks on the areas where they differ. It was created as a learning exercise to practice Python, Tkinter, threading and Pygame, and version 1.0 is also available as a Windows installer (.msi). The game is designed to improve observation and attention to detail. 

Version 1.0 – 20.11.2026 (created 18.07.2026, extended 14.10.2026, extended 20.11.2026)
Technologies: Python 3.13

Modules: os, sys, threading, queue, tkinter, pygame, pillow (grid script only)


## Game Preview – version 1.0

<p align="center">
  <img src="docs/intro.png" width="600"><br>
  <em>Intro with the game rules</em>
</p>

<p align="center">
  <img src="docs/level1.png" width="295">
  <img src="docs/level3.png" width="295"><br>
  <em>Level 1 and Level 3, found differences are marked in red</em>
</p>

<p align="center">
  <img src="docs/reward.png" width="295">
  <img src="docs/ending.png" width="295"><br>
  <em>Reward after a level and the final screen</em>
</p>


### 1. How to Run?

🔹 Windows installer
Download `FindTheDifferences.msi` from [Releases → v1.0](https://github.com/kamila-dudzinska/Game---Find-Differences/releases/tag/v1.0) and run it. The game is installed with a shortcut in the Start menu and on the desktop. Windows may show a SmartScreen warning because the installer is not signed: click "More info" → "Run anyway".

🔹 Python Source Code (IDE)
1. Install Python ≥ 3.10 (Tkinter is included with Python).
2. Install the libraries:

```bash
pip install -r requirements.txt
```

3. Run the game:

```bash
python diff_old.py
```

You can also open `diff_old.py` in your IDE (e.g. Spyder, VS Code, PyCharm) and run it from there.


### 2. Game Rules
Compare the two images displayed side by side.
Click on the locations where you spot differences.
After finding all differences, you get an artifact and go to the next level.
There are 3 levels and 3 artifacts to collect: 🟢 green amulet, 🧭 medallion, 🪲 scarab.
Before each level you see a short description of the picture, and the time counts from your first click.


### 3. Project Structure
```
Game/
│
├── diff_old.py          # Main game script: intro, levels, rewards, ending
├── dif_grid.py          # Helper tool: coordinate grid on each level picture
├── requirements.txt     # pygame + pillow
│
├── images/              # Level pictures, intro and ending graphics
│   └── rewards/         # Artifacts: amulet, medallion, scarab
├── music/               # Background music
├── msi/                 # Installer: WiX file, icon, build steps
└── docs/                # Screenshots for this README
```


### 4.A Lessons Learned

During the development of this project, I learned several key concepts:

* Adding a coordinate grid tool – I created a coordinate grid overlay that helped me precisely determine the locations of differences in the images. This made player click validation much more accurate.

* Learning Tkinter – I gained a better understanding of event loops, button handling, and working with the Canvas widget.

* Threading – The end-of-level window runs in a separate thread and talks to the game through `queue.Queue` and `threading.Event`, so the game window never freezes.

* Debugging and exporting to .exe – After many attempts with PyInstaller, I successfully packaged the game into an executable file and resolved issues related to resources and file paths (first version of the game).

* Working in Spyder – Spyder keeps its own hidden Tk window, so `mainloop()` has to be closed with `window.quit()`, and fonts created in threads need `root=window`.


### 4.B Improvements Implemented

While working on the project, I focused on improving the game's functionality and maintainability:

* Improved game loop structure – Screen rendering and the restart / next level / exit queue now work correctly every frame. The list of discovered differences is generated dynamically (`[False] * len(regiony)`), making it easy to add new differences or levels.

* Enhanced grid script and new overlay layer – Improved the coordinate calibration tool and added an additional overlay layer for better visualization and debugging.

* Added a new level with multiple differences. Refactored the codebase to make adding new levels easier and more scalable.

* Added rewards for completing a level.

* Fixed the "Play" button.

* Version 1.0 (20.11.2026):
  * Level 3 (Paraguay) with 5 differences.
  * One artifact as a reward after each level: green amulet, medallion, scarab.
  * Intro with a picture and a parchment panel with the game rules.
  * Final screen with a golden "Congratulations!" and Play again / Exit buttons.
  * Background music in a loop.
  * Simpler HUD: Level, Found and Time (the miss counter was removed).
  * The grid script creates grids for all 3 levels in one run.
  * Windows installer (.msi) built with PyInstaller and WiX Toolset.


### Change of Concept

While working on the project I came up with a new idea for the visual side of the game. The first plan used colourful cartoon icons as rewards. As the levels grew, I decided that a travel and treasure-hunting theme fits the pictures better: an explorer's desk with a map, and an artifact to collect for each level.

Because of that I removed the graphics that no longer matched the new concept. It was a deliberate design decision: I wanted to finish a complete and consistent version 1.0.


### 5. Future Development

In my free time, I plan to:

* Add more levels with new image pairs.
* Add a "Hint" button.


### 6. What Does This Project Demonstrate?

This project is a great example of combining:

* Tkinter – for application window management.
* Pygame – for rendering the game, mouse clicks and background music.
* Image processing techniques – for identifying and marking differences.
* GUI geometry debugging – through custom calibration tools.
* Packaging Python applications into an executable (.exe) and a Windows installer (.msi).
* Creating supporting development tools (such as image grid overlays) that streamline the development process.



### 🎵 Credits

Music: "Travel" by [AtlasAudio](https://pixabay.com/users/atlasaudio-54514918/) from [Pixabay](https://pixabay.com/music/) (track ID 576658), used under the [Pixabay Content License](https://pixabay.com/service/license/).

Inspiration: This project was inspired by Mariusz Krzysiak's course [“Nauka Pythona poprzez tworzenie gier w Pygame Zero”](https://www.udemy.com/course/nauka-pythona-poprzez-tworzenie-gier-w-pygame-zero/) (Learning Python by building games in Pygame Zero). I came back to it in 2026 and used what I learned about Tkinter in this game and in my SAP Ariba data generator.

<hr style="border:3px solid #AEC6CF;">




### Contact:
[![Kamila Dudzińska](https://img.shields.io/badge/Kamila%20Dudzińska-ff69b4?style=for-the-badge)](mailto:kamila.dudzinska@onet.pl)
[![Email](https://img.shields.io/badge/Email-555555?style=for-the-badge)](mailto:kamila.dudzinska@onet.pl)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge)](https://www.linkedin.com/flagship-web/in/kamila-dudzi%C5%84ska-856bb31b8/)

<br></br>



--------------------------------------------------------------------------------------------------------------------------------------------------------

## 🎮 Gra „Znajdź różnice” – wersja 1.0


Projekt to prosta gra logiczna typu „znajdź różnice”, w której gracz porównuje dwa niemal identyczne obrazy i wskazuje miejsca, w których obrazki różnią się od siebie.
Powstała jako ćwiczenie w nauce Pythona, Tkintera, wątków (threading) i Pygame, a wersja 1.0 jest też dostępna jako instalator Windows (.msi). Gra ma na celu rozwijanie spostrzegawczości. 💡


Wersja 1.0 – 20.11.2026 (powstała 18.07.2026, rozszerzona 14.10.2026 & 20.11.2026)

Technologie: Python 3.13

Moduły: os, sys, threading, queue, tkinter, pygame, pillow (tylko skrypt siatki)


### 🎮 Podgląd gry

<p align="center">
  <img src="docs/intro.png" width="600"><br>
  <em>Intro z zasadami gry</em>
</p>

<p align="center">
  <img src="docs/level1.png" width="295">
  <img src="docs/level3.png" width="295"><br>
  <em>Level 1 i Level 3, znalezione różnice są zaznaczone na czerwono</em>
</p>

<p align="center">
  <img src="docs/reward.png" width="295">
  <img src="docs/ending.png" width="295"><br>
  <em>Nagroda po levelu i ekran końcowy</em>
</p>


### 1. Jak uruchomić?

🔹 Instalator Windows
Pobierz `FindTheDifferences.msi` z [Releases → v1.0](https://github.com/kamila-dudzinska/Game---Find-Differences/releases/tag/v1.0) i uruchom go. Gra zainstaluje się ze skrótem w menu Start i na pulpicie. Windows może pokazać ostrzeżenie SmartScreen, bo instalator nie jest podpisany: kliknij „Więcej informacji” → „Uruchom mimo to”.

🔹 Kod w Python (IDE)
1. Zainstaluj Pythona ≥ 3.10 (Tkinter jest w zestawie z Pythonem).

2. Zainstaluj biblioteki:

```bash
pip install -r requirements.txt
```

3. Uruchom grę:

```bash
python diff_old.py
```

Możesz też otworzyć `diff_old.py` w IDE (np. Spyder, VS Code, PyCharm) i uruchomić go stamtąd.


### 2. Zasady gry
Porównaj dwa obrazy obok siebie.

Kliknij miejsca, w których zauważysz różnice.

Po znalezieniu wszystkich różnic dostajesz artefakt i przechodzisz do kolejnego poziomu.

Są 3 levele i 3 artefakty do zebrania: 🟢 zielony amulet, 🧭 medalion, 🪲 skarabeusz.

Przed każdym levelem zobaczysz krótki opis zdjęcia, a czas liczy się od pierwszego kliknięcia.






### 3. Struktura projektu

```
Game/
│
├── diff_old.py          # Główny skrypt gry: intro, levele, nagrody, zakończenie
├── dif_grid.py          # Skrypt pomocniczy: siatka współrzędnych na obrazach leveli
├── requirements.txt     # pygame + pillow
│
├── images/              # Obrazy leveli, grafika intro i zakończenia
│   └── rewards/         # Artefakty: amulet, medalion, skarabeusz
├── music/               # Muzyka w tle
├── msi/                 # Instalator: plik WiX, ikona, kroki budowania
└── docs/                # Zrzuty ekranu do README
```






### 4.A Czego się nauczyłam?
Podczas tworzenia projektu nauczyłam się kilku kluczowych rzeczy:

* Dodanie skryptu z gridem — stworzyłam siatkę współrzędnych- precyzyjne określenie parametry różnic na obrazach. Dzięki temu kliknięcia gracza są jeszcze bardziej weryfikowane.

* Poznanie Tkintera — zrozumiałam, jak działa pętla zdarzeń, obsługa przycisków i Canvas. 

* Threading — okno końca levelu działa w osobnym wątku i komunikuje się z grą przez `queue.Queue` i `threading.Event`, więc okno gry się nie zawiesza.

* Debugowanie i eksport do .exe — po kilkunastu próbach z pyinstaller udało się poprawnie zapisać grę jako plik wykonywalny, rozwiązując błędy z zasobami i ścieżkami (pierwsza wersja gry). Problem ze scieżką do obrazka, ze wzgledu na znak '\' wyrzucało do głównego katalogu na dysku + problem z rozpakowaniem pliku, dlatego potem zostało dodane "katalog = getattr(sys, '_MEIPASS', ...)"

* Praca w Spyderze — odkryłam, że Spyder trzyma własne, ukryte okno Tk, więc `mainloop()` trzeba zamykać przez `window.quit()`, a czcionki w wątkach potrzebują `root=window`.


### 4.B Wprowadzone ulepszenia:
Podczas pracy nad projektem skupiłam się na poprawie funkcjonalności i działania gry:

* Poprawiona struktura pętli: rysowanie ekranu i obsługa kolejki restart / następny level / exit działają w każdej klatce. Lista znalezionych różnic jest tworzona dynamicznie (`[False] * len(regiony)`), więc łatwo dodać kolejne różnice lub poziomy :)

* poprawa skryptu siatki i dodanie nowej warstwy overlay

* dodany nowy level z wieloma różnicami - refaktoryzacja kodu, w taki sposób, by dodawanie nowych leveli było łatwe

* dodane nagrody za przejście levelu

* poprawiony przycisk 'Play'

* Wersja 1.0 (20.11.2026):
  * Level 3 (Paragwaj) z 5 różnicami.
  * Jeden artefakt jako nagroda po każdym levelu: zielony amulet, medalion, skarabeusz.
  * Intro z grafiką i panelem jak pergamin z zasadami gry.
  * Ekran końcowy ze złotym „Congratulations!” i przyciskami Play again / Exit.
  * Muzyka w tle w pętli.
  * Prostszy pasek: Level, Found i Time (licznik pudeł został usunięty).
  * Skrypt siatki tworzy siatki dla wszystkich 3 leveli za jednym razem.
  * Instalator Windows (.msi) zbudowany przez PyInstaller i WiX Toolset.


### Zmiana koncepcji

W trakcie pracy nad projektem pojawił się nowy pomysł na oprawę wizualną gry. Pierwszy plan zakładał kolorowe, kreskówkowe ikonki jako nagrody. Wraz z kolejnymi levelami uznałam, że do zdjęć lepiej pasuje motyw podróży i poszukiwania skarbów: biurko odkrywcy z mapą i artefakt do zdobycia za każdy level.

Dlatego usunęłam grafiki, które nie pasowały już do nowej koncepcji. To była świadoma decyzja projektowa: chciałam skończyć kompletną i spójną wersję 1.0.



### 5. Dalszy rozwój:
W wolnym czasie planuję:

* Dodać kolejne levele z nowymi parami zdjęć.
* Dodać przycisk „Podpowiedź”.


### 💡 Co pokazuje ten projekt?
Ten projekt jest świetnym przykładem połączenia:

* Tkinter – do zarządzania oknami aplikacji
* Pygame – do rysowania gry, obsługi kliknięć i muzyki w tle
* Przetwarzania obrazów – do zaznaczania różnic
* Debugowania geometrii GUI
* Pakowania aplikacji Python do pliku .exe i instalatora Windows (.msi)
* Tworzenia narzędzi pomocniczych (np. siatki nakładanej na obraz) wspierających proces tworzenia



### 🎵 Źródła

Muzyka: „Travel” – [AtlasAudio](https://pixabay.com/users/atlasaudio-54514918/), z [Pixabay](https://pixabay.com/music/) (ID utworu 576658), na [licencji Pixabay](https://pixabay.com/service/license/).

Inspiracja: Inspiracja: Projekt powstał z inspiracji kursem Mariusza Krzysiaka [„Nauka Pythona poprzez tworzenie gier w Pygame Zero”](https://www.udemy.com/course/nauka-pythona-poprzez-tworzenie-gier-w-pygame-zero/). Wróciłam do niego w 2026 roku, a wiedzę o Tkinterze wykorzystałam w tej grze i w generatorze danych SAP Ariba.

<hr style="border:3px solid #AEC6CF;">



### Contact:
[![Kamila Dudzińska](https://img.shields.io/badge/Kamila%20Dudzińska-ff69b4?style=for-the-badge)](mailto:kamila.dudzinska@onet.pl)
[![Email](https://img.shields.io/badge/Email-555555?style=for-the-badge)](mailto:kamila.dudzinska@onet.pl)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge)](https://www.linkedin.com/flagship-web/in/kamila-dudzi%C5%84ska-856bb31b8/)

<br></br>
