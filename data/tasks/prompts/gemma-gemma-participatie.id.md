Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 15 hubungan.
Judul: Participatie

Elemen:
E1. Grouping "Participatie"
E2. BusinessObject "Doelgroep" (di dalam E1)
E3. BusinessObject "Tegenprestatie" (di dalam E1)
E4. BusinessObject "Fraudegegevens" (di dalam E1)
E5. BusinessObject "IngeschrevenPersoon"
E6. BusinessObject "Regeling" (di dalam E1)
E7. BusinessObject "Client"
E8. BusinessObject "Inkomensvoorziening" (di dalam E1)
E9. BusinessObject "Traject" (di dalam E1)
E10. BusinessObject "Participatiedossier" (di dalam E1)
E11. BusinessObject "Clientbegeleider"

Hubungan:
R1. Association dengan isDirected=true dari E10 ke E11
R2. Association dengan isDirected=true dari E7 ke E10 "heeft"
R3. Association dengan isDirected=true dari E7 ke E3 "levert tegenprestatie"
R4. Association dengan isDirected=true dari E7 ke E8 "heeft voorziening"
R5. Association dengan isDirected=true dari E7 ke E4 "heeft fraudegegevens"
R6. Association dengan isDirected=true dari E7 ke E8 "Voorziening Bijstandspartij"
R7. Association dengan isDirected=true dari E7 ke E9 "heeft participatietraject"
R8. Association dengan isDirected=true dari E7 ke E2 "valt binnen doelgroep"
R9. Association dengan isDirected=true dari E7 ke E6 "heeft regeling"
R10. Association dengan isDirected=true dari E7 ke E8 "is partner van"
R11. Association dengan isDirected=true dari E5 ke E8 "heeft uitkering"
R12. Association dengan isDirected=true dari E5 ke E6
R13. Association dengan isDirected=true dari E5 ke E4 "heeft financiele situatie"
R14. Association dengan isDirected=true dari E11 ke E9 "begeleidt"
R15. Association dengan isDirected=true dari E11 ke E8
