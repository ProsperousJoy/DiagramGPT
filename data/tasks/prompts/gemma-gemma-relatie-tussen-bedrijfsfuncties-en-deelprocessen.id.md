Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 4 hubungan.
Judul: Relatie tussen bedrijfsfuncties en deelprocessen

Elemen:
E1. BusinessFunction "Klant- en keteninteractie"
E2. BusinessFunction "Ontvangst"
E3. BusinessFunction "Uitvoering"
E4. BusinessProcess "Uitvoeren intake" (di dalam E1)
E5. BusinessProcess "Toetsen indieningsvereisten" (di dalam E2)
E6. BusinessProcess "Behandelen inhoudelijk" (di dalam E3)
E7. BusinessProcess "Leveren besluit" (di dalam E1)
E8. BusinessProcess "Besluiten aanvraag" (di dalam E3)

Hubungan:
R1. Triggering dari E8 ke E7
R2. Triggering dari E6 ke E8
R3. Triggering dari E5 ke E6
R4. Triggering dari E4 ke E5
