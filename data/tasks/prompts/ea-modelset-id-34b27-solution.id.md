Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 6 hubungan.
Judul: Solution

Elemen:
E1. ApplicationService "Documentation website"
E2. ApplicationService "Mobile App"
E3. ApplicationService "Landing website"
E4. ApplicationService "Wiki"
E5. ApplicationService "Portfolio website"
E6. ApplicationComponent "Portfolio page" (di dalam E5)
E7. ApplicationComponent "G.I.N.G.E.R. docs" (di dalam E1)
E8. ApplicationComponent "docs" (di dalam E1)
E9. ApplicationComponent "Malibu-point entry" (di dalam E2)
E10. ApplicationComponent "Landing static page" (di dalam E3)
E11. ApplicationComponent "Dokuwiki" (di dalam E4)
E12. ApplicationService "Zoo-web: website infrastructure"

Hubungan:
R1. Serving dari E4 ke E12
R2. Serving dari E3 ke E12
R3. Serving dari E5 ke E12
R4. Serving dari E2 ke E12
R5. Serving dari E1 ke E12
R6. Association dari E7 ke E8
