Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 5 hubungan.
Judul: layered

Elemen:
E1. BusinessActor "Everyone"
E2. BusinessRole "Portfolio website service"
E3. BusinessProcess "Show portfolio webpage" (di dalam E2)
E4. BusinessProcess "Send contact request" (di dalam E2)
E5. ApplicationService "Portfolio website"
E6. ApplicationService "Contact form handler"
E7. ApplicationComponent "Apache"
E8. ApplicationComponent "G.I.N.G.E.R."

Hubungan:
R1. Assignment dari E1 ke E2
R2. Serving dari E6 ke E2
R3. Serving dari E5 ke E2
R4. Realization dari E7 ke E5
R5. Realization dari E8 ke E6
