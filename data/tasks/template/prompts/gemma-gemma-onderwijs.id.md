Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 24 hubungan.
Judul: Onderwijs

Elemen:
E1. BusinessObject "Ziekmelding Leerlingenvervoer"
E2. BusinessObject "Doorgeleiding OM"
E3. BusinessObject "Verzuimmelding"
E4. BusinessObject "NietNatuurlijkPersoon"
E5. BusinessObject "Vrijstelling"
E6. BusinessObject "Procesverbaal Onderwijs"
E7. BusinessObject "Sportlocatie"
E8. Grouping "Onderwijs"
E9. BusinessObject "Leerjaar" (di dalam E8)
E10. BusinessObject "Klacht Leerlingenvervoer"
E11. BusinessObject "Ouder Of Verzorger" (di dalam E8)
E12. BusinessObject "IngeschrevenPersoon"
E13. BusinessObject "School" (di dalam E8)
E14. BusinessObject "Uitschrijving" (di dalam E8)
E15. BusinessObject "Leerling" (di dalam E8)
E16. BusinessObject "Onderwijsloopbaan" (di dalam E8)
E17. BusinessObject "Startkwalificatie" (di dalam E8)
E18. BusinessObject "Beslissing"
E19. BusinessObject "Loopbaanstap" (di dalam E8)
E20. BusinessObject "Inschrijving" (di dalam E8)
E21. BusinessObject "Onderwijsniveau" (di dalam E8)
E22. BusinessObject "AanvraagOfMelding"

Hubungan:
R1. Association dengan isDirected=true dari E20 ke E13 "heeft"
R2. Specialization dari E13 ke E4
R3. Association dengan isDirected=true dari E13 ke E16 "kent"
R4. Association dengan isDirected=true dari E13 ke E7 "gebruikt"
R5. Association dengan isDirected=true dari E13 ke E14 "heeft"
R6. Association dengan isDirected=true dari E15 ke E17 "heeft"
R7. Association dengan isDirected=true dari E15 ke E6 "betreft leerling"
R8. Association dengan isDirected=true dari E15 ke E5 "heeft"
R9. Association dengan isDirected=true dari E15 ke E3 "heeft"
R10. Specialization dari E15 ke E12
R11. Association dengan isDirected=true dari E15 ke E1 "betreft"
R12. Association dengan isDirected=true dari E15 ke E16 "heeft"
R13. Association dengan isDirected=true dari E15 ke E14 "heeft"
R14. Association dengan isDirected=true dari E15 ke E20 "heeft"
R15. Specialization dari E11 ke E12
R16. Association dengan isDirected=true dari E2 ke E11 "verantwoordelijk ouder"
R17. Association dengan isDirected=true dari E6 ke E11 "verantwoordelijke ouder"
R18. Association dengan isDirected=true dari E22 ke E15 "betreft"
R19. Association dengan isDirected=true dari E22 ke E13 "betreft"
R20. Association dengan isDirected=true dari E18 ke E15 "betreft"
R21. Association dengan isDirected=true dari E18 ke E13 "betreft"
R22. Association dengan isDirected=true dari E5 ke E13 "heeft"
R23. Association dengan isDirected=true dari E3 ke E13 "heeft"
R24. Association dengan isDirected=true dari E10 ke E15 "betreft"
