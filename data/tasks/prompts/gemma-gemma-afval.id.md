Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 18 hubungan.
Judul: Afval

Elemen:
E1. Grouping "Afval"
E2. BusinessObject "Vuilniswagen" (di dalam E1)
E3. BusinessObject "Rit" (di dalam E1)
E4. BusinessObject "Ophaalmoment" (di dalam E1)
E5. BusinessObject "Container" (di dalam E1)
E6. BusinessObject "Locatie" (di dalam E1)
E7. BusinessObject "Prijsafspraak" (di dalam E1)
E8. BusinessObject "Route" (di dalam E1)
E9. BusinessObject "Storting" (di dalam E1)
E10. BusinessObject "Fractie" (di dalam E1)
E11. BusinessObject "Pas" (di dalam E1)
E12. BusinessObject "Milieustraat" (di dalam E1)
E13. BusinessObject "Melding" (di dalam E1)
E14. BusinessObject "AanvraagOfMelding"

Hubungan:
R1. Specialization dari E13 ke E14
R2. Association dengan isDirected=true dari E13 ke E10 "betreft"
R3. Association dengan isDirected=true dari E13 ke E6 "betreft"
R4. Association dengan isDirected=true dari E8 ke E10 "ophalen"
R5. Association dengan isDirected=true dari E8 ke E6 "gaat langs"
R6. Association dengan isDirected=true dari E3 ke E2 "uitgevoerd met"
R7. Association dengan isDirected=true dari E3 ke E4 "heeft"
R8. Association dengan isDirected=true dari E3 ke E8 "volgens"
R9. Association dengan isDirected=true dari E7 ke E10 "betreft"
R10. Association dengan isDirected=true dari E4 ke E5 "gelost"
R11. Association dengan isDirected=true dari E4 ke E6 "gestopt op"
R12. Association dengan isDirected=true dari E11 ke E9 "uitgevoerde storting"
R13. Association dengan isDirected=true dari E11 ke E12 "geldig voor"
R14. Association dengan isDirected=true dari E12 ke E10 "inzamelpunt van"
R15. Association dengan isDirected=true dari E9 ke E10 "fractie"
R16. Association dengan isDirected=true dari E9 ke E12 "bij"
R17. Association dengan isDirected=true dari E5 ke E6 "heeft"
R18. Association dengan isDirected=true dari E5 ke E10 "geschikt voor"
