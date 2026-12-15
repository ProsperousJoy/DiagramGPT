Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 12 hubungan.
Judul: Sport

Elemen:
E1. Grouping "Sport"
E2. BusinessObject "NietNatuurlijkPersoon"
E3. BusinessObject "Sport" (di dalam E1)
E4. BusinessObject "Sportvereniging" (di dalam E1)
E5. BusinessObject "Sportpark" (di dalam E1)
E6. BusinessObject "Veld" (di dalam E1)
E7. BusinessObject "Belijning" (di dalam E1)
E8. BusinessObject "Bezetting" (di dalam E1)
E9. BusinessObject "Sportlocatie" (di dalam E1)
E10. BusinessObject "Sportmateriaal" (di dalam E1)
E11. BusinessObject "Binnenlocatie" (di dalam E1)
E12. BusinessObject "Onderhoudskosten" (di dalam E1)
E13. BusinessObject "School"
E14. BusinessObject "Wijk"
E15. BusinessObject "Verblijfsobject"

Hubungan:
R1. Association dengan isDirected=true dari E6 ke E7 "heeft"
R2. Specialization dari E11 ke E9
R3. Association dengan isDirected=true dari E11 ke E15 "is gevestigd in"
R4. Association dengan isDirected=true dari E11 ke E10 "heeft"
R5. Association dengan isDirected=true dari E11 ke E7 "heeft"
R6. Association dengan isDirected=true dari E11 ke E14 "bedient"
R7. Association dengan isDirected=true dari E4 ke E9 "gebruikt"
R8. Association dengan isDirected=true dari E4 ke E3 "oefent uit"
R9. Specialization dari E4 ke E2
R10. Specialization dari E5 ke E9
R11. Association dengan isDirected=true dari E5 ke E6 "heeft"
R12. Association dengan isDirected=true dari E13 ke E9 "gebruikt"
