Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 8 hubungan.
Judul: Application

Elemen:
E1. BusinessActor "Everyone"
E2. ApplicationComponent "M.I.S.T.R.A."
E3. Node "back-up server"
E4. ApplicationComponent "Zoo Web" (di dalam E3)
E5. Node "raspberry pi 4"
E6. ApplicationComponent "Zoo Museum" (di dalam E3)
E7. ApplicationComponent "Landing Page" (di dalam E4)
E8. ApplicationComponent "Malibu Point Home Assistant" (di dalam E5)
E9. ApplicationComponent "Personal Website" (di dalam E4)
E10. BusinessActor "MEEEEEE"
E11. ApplicationComponent "Glances Client" (di dalam E5)
E12. ApplicationComponent "Database" (di dalam E5)
E13. ApplicationComponent "UFW" (di dalam E14)
E14. Node "file server"
E15. Artifact "Firewall configuration" (di dalam E3)
E16. ApplicationComponent "file store" (di dalam E14)

Hubungan:
R1. Triggering dari E2 ke E6
R2. Triggering dari E2 ke E8
R3. Association dari E13 ke E15
R4. Triggering dari E8 ke E6
R5. Triggering dari E8 ke E11
R6. Serving dari E8 ke E12
R7. Triggering dari E10 ke E8
R8. Triggering dari E1 ke E4
