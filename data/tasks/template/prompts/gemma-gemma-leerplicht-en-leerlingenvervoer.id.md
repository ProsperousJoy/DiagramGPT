Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 27 hubungan.
Judul: Leerplicht en Leerlingenvervoer

Elemen:
E1. BusinessObject "Medewerker"
E2. BusinessObject "Leverancier"
E3. Grouping "Leerplicht en Leerlingenvervoer"
E4. BusinessObject "Doorgeleiding OM" (di dalam E3)
E5. BusinessObject "Leerplichtambtenaar" (di dalam E3)
E6. BusinessObject "Ouder Of Verzorger"
E7. BusinessObject "HALT-verwijzing" (di dalam E3)
E8. BusinessObject "Procesverbaal Onderwijs" (di dalam E3)
E9. BusinessObject "Beslissing" (di dalam E3)
E10. BusinessObject "Vervoerder" (di dalam E3)
E11. BusinessObject "Beschikking Leerlingenvervoer" (di dalam E3)
E12. BusinessObject "Ziekmelding Leerlingenvervoer" (di dalam E3)
E13. BusinessObject "School"
E14. BusinessObject "AanvraagOfMelding"
E15. BusinessObject "AanvraagOfMelding" (di dalam E3)
E16. BusinessObject "Aanvraag Leerlingenvervoer" (di dalam E3)
E17. BusinessObject "Klacht Leerlingenvervoer" (di dalam E3)
E18. BusinessObject "Vrijstelling" (di dalam E3)
E19. BusinessObject "Verzuimmelding" (di dalam E3)
E20. BusinessObject "Leerling"

Hubungan:
R1. Specialization dari E5 ke E1
R2. Association dengan isDirected=true dari E5 ke E8 "opgelegd door"
R3. Association dengan isDirected=true dari E8 ke E6 "verantwoordelijke ouder"
R4. Specialization dari E8 ke E9
R5. Association dengan isDirected=true dari E9 ke E20 "betreft"
R6. Association dengan isDirected=true dari E9 ke E13 "betreft"
R7. Association dengan isDirected=true dari E9 ke E5 "behandelaar"
R8. Association dengan isDirected=true dari E4 ke E6 "verantwoordelijk ouder"
R9. Specialization dari E4 ke E9
R10. Specialization dari E10 ke E2
R11. Association dengan isDirected=true dari E17 ke E20 "betreft"
R12. Association dengan isDirected=true dari E17 ke E10 "betreft"
R13. Specialization dari E11 ke E9
R14. Association dengan isDirected=true dari E11 ke E10 "vervoerder"
R15. Specialization dari E15 ke E14
R16. Association dengan isDirected=true dari E15 ke E9 "leidt tot"
R17. Association dengan isDirected=true dari E15 ke E20 "betreft"
R18. Association dengan isDirected=true dari E15 ke E13 "betreft"
R19. Specialization dari E19 ke E15
R20. Association dengan isDirected=true dari E19 ke E13 "heeft"
R21. Specialization dari E7 ke E9
R22. Specialization dari E18 ke E9
R23. Association dengan isDirected=true dari E18 ke E13 "heeft"
R24. Association dengan isDirected=true dari E20 ke E18 "heeft"
R25. Association dengan isDirected=true dari E20 ke E12 "betreft"
R26. Association dengan isDirected=true dari E20 ke E19 "heeft"
R27. Association dengan isDirected=true dari E20 ke E8 "betreft leerling"
