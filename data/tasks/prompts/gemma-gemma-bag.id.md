Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 11 hubungan.
Judul: BAG

Elemen:
E1. Grouping "BAG"
E2. BusinessObject "Buurt" (di dalam E1)
E3. BusinessObject "Wijk" (di dalam E1)
E4. BusinessObject "OpenbareRuimte" (di dalam E1)
E5. BusinessObject "Nummeraanduiding" (di dalam E1)
E6. BusinessObject "Woonplaats" (di dalam E1)
E7. BusinessObject "Gemeente" (di dalam E1)
E8. BusinessObject "AdresseerbaarObject" (di dalam E1)
E9. BusinessObject "Pand" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E2 ke E3 "ligt in"
R2. Association dengan isDirected=true dari E3 ke E6 "Ligt in"
R3. Association dengan isDirected=true dari E4 ke E6 "Ligt in"
R4. Association dengan isDirected=true dari E4 ke E2 "Ligt in"
R5. Association dengan isDirected=true dari E6 ke E7 "Ligt in"
R6. Association dengan isDirected=true dari E7 ke E7 "is overgegaan in"
R7. Association dengan isDirected=true dari E5 ke E6 "Ligt in"
R8. Association dengan isDirected=true dari E5 ke E4 "Ligt aan"
R9. Association dengan isDirected=true dari E8 ke E5 "Heeft als hoofdadres"
R10. Association dengan isDirected=true dari E8 ke E9 "Maakt deel uit van"
R11. Association dengan isDirected=true dari E8 ke E5 "Heeft als Nevenadres"
