Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 14 hubungan.
Judul: Archeologie

Elemen:
E1. Grouping "Archeologie"
E2. BusinessObject "Magazijnlocatie" (di dalam E1)
E3. BusinessObject "locatie" (di dalam E1)
E4. BusinessObject "Archeologiebesluit" (di dalam E1)
E5. BusinessObject "Magazijnplaatsing" (di dalam E1)
E6. BusinessObject "Project" (di dalam E1)
E7. BusinessObject "Put" (di dalam E1)
E8. BusinessObject "Vlak" (di dalam E1)
E9. BusinessObject "Spoor" (di dalam E1)
E10. BusinessObject "Vulling" (di dalam E1)
E11. BusinessObject "Vondst" (di dalam E1)
E12. BusinessObject "boring" (di dalam E1)
E13. BusinessObject "Artefact" (di dalam E1)
E14. BusinessObject "Vindplaats" (di dalam E1)
E15. BusinessObject "Kaart" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E2 "staat op"
R2. Association dengan isDirected=true dari E5 ke E6 "hoort bij"
R3. Association dengan isDirected=true dari E6 ke E12 "heeft"
R4. Association dengan isDirected=true dari E6 ke E7 "heeft"
R5. Association dengan isDirected=true dari E6 ke E3 "wordt begrensd door"
R6. Association dengan isDirected=true dari E6 ke E4 "heeft"
R7. Association dengan isDirected=true dari E13 ke E5 "vindbaar op"
R8. Association dengan isDirected=true dari E9 ke E10 "heeft"
R9. Association dengan isDirected=true dari E10 ke E11 "heeft"
R10. Association dengan isDirected=true dari E8 ke E9 "heeft"
R11. Association dengan isDirected=true dari E14 ke E6 "hoort bij"
R12. Association dengan isDirected=true dari E7 ke E3 "heeft locatie"
R13. Association dengan isDirected=true dari E7 ke E8 "heeft"
R14. Association dengan isDirected=true dari E11 ke E13 "bevat"
