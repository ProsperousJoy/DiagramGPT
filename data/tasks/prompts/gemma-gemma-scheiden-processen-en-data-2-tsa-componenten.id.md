Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 4 elemen dan 2 hubungan.
Judul: Scheiden processen en data 2 TSA-componenten

Elemen:
E1. ApplicationComponent "Taak-specifiek component 1"
E2. DataObject "Herbruikbare Data" (di dalam E1)
E3. ApplicationInterface "API" (di dalam E1)
E4. ApplicationComponent "Taak-specifiek component 2"

Hubungan:
R1. Flow dari E3 ke E4
R2. Access dengan accessType=Read dari E3 ke E2
