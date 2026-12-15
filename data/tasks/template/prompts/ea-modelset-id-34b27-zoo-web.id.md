Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 9 hubungan.
Judul: Zoo-web

Elemen:
E1. BusinessActor "Everyone"
E2. ApplicationComponent "Cloudflare"
E3. Grouping "Zoo-web"
E4. ApplicationComponent "web server" (di dalam E3)
E5. ApplicationComponent "Let's encrypt" (di dalam E4)
E6. ApplicationComponent "Dokuwiki" (di dalam E3)
E7. ApplicationComponent "Landing static page" (di dalam E3)
E8. ApplicationComponent "virtual sites" (di dalam E4)
E9. ApplicationComponent "G.I.N.G.E.R. docs" (di dalam E3)
E10. ApplicationComponent "docs" (di dalam E3)
E11. ApplicationComponent "Portfolio page" (di dalam E3)
E12. ApplicationComponent "Malibu-point entry" (di dalam E3)
E13. ApplicationComponent "Home Assistant" (di dalam E3)

Hubungan:
R1. Triggering dari E1 ke E2
R2. Triggering dari E12 ke E13
R3. Triggering dari E4 ke E6
R4. Triggering dari E8 ke E10
R5. Triggering dari E8 ke E12
R6. Triggering dari E8 ke E11
R7. Triggering dari E8 ke E7
R8. Association dari E9 ke E10
R9. Triggering dari E2 ke E4
