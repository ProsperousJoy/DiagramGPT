Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 1 hubungan.
Judul: Scheiden processen en data met vijflaagsmodel

Elemen:
E1. BusinessRole "Dienstenafnemer"
E2. ApplicationComponent "Taak-specifiek component 1" (di dalam E1)
E3. BusinessRole "Intermediair"
E4. BusinessRole "Dienstenaanbieder"
E5. ApplicationComponent "Register component" (di dalam E4)
E6. ApplicationInterface "API" (di dalam E5)
E7. DataObject "Herbruikbare Data" (di dalam E5)

Hubungan:
R1. Access dengan accessType=Read dari E6 ke E7
