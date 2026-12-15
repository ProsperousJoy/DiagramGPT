Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: Scheiden processen en data met register-component

Elemen:
E1. ApplicationComponent "Register component"
E2. ApplicationComponent "Taak-specifiek component 1"
E3. ApplicationInterface "API" (di dalam E1)
E4. ApplicationComponent "Taak-specifiek component 2"
E5. DataObject "Herbruikbare Data" (di dalam E1)

Hubungan:
R1. Flow dari E2 ke E3
R2. Access dengan accessType=Read dari E3 ke E5
R3. Flow dari E3 ke E2
R4. Flow dari E3 ke E4
