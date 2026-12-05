Find the Differences - budowanie MSI (2026-11-21)
=================================================
Wersja: 1.0.0.0
UpgradeCode (NIE ZMIENIAC w kolejnych wersjach): dbceb7e7-d0db-46c7-b42c-8ef00b65b4e9
Product Id="*" + MajorUpgrade -> nowa wersja automatycznie usuwa stara.

Zrodlo: Game\old\diff_old.py, ikona msi\game.ico (z images\rewards\amulet.png)
Python: C:\Python313 (pygame 2.6.1, pyinstaller 6.21)

Kroki (PowerShell):
  1) w folderze Game\old:
     python -m PyInstaller --noconfirm --onefile --windowed --name FindTheDifferences --icon msi\game.ico --add-data "images;images" --add-data "music;music" diff_old.py
  2) w folderze Game\old\msi:
     & "C:\Program Files (x86)\WiX Toolset v3.11\bin\candle.exe" installer.wxs
     & "C:\Program Files (x86)\WiX Toolset v3.11\bin\light.exe" installer.wixobj -ext WixUIExtension -out FindTheDifferences.msi

Kolejna wersja: podnies Version w installer.wxs (np. 1.1.0.0), reszta bez zmian.
Instalacja: C:\Program Files (x86)\Find the Differences, skrot w menu Start i na pulpicie.
