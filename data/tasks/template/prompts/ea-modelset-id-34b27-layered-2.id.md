Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 4 hubungan.
Judul: layered

Elemen:
E1. BusinessRole "Watch movies (copy)"
E2. BusinessRole "Play video games (copy)"
E3. BusinessProcess "From USB (copy)" (di dalam E1)
E4. BusinessProcess "On the Web (copy)" (di dalam E1)
E5. BusinessProcess "From DVD (copy)" (di dalam E1)
E6. BusinessProcess "Play retro games (copy)" (di dalam E2)
E7. ApplicationService "DVD Player (copy)"
E8. ApplicationService "Chromecast (copy)"
E9. ApplicationComponent "VLC (copy)"
E10. ApplicationComponent "DVD Codex (copy)"

Hubungan:
R1. Serving dari E8 ke E1
R2. Serving dari E7 ke E1
R3. Realization dari E9 ke E7
R4. Realization dari E10 ke E7
