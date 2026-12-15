Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 21 hubungan.
Judul: Griffie

Elemen:
E1. BusinessObject "Ingezetene"
E2. BusinessObject "Video-opname"
E3. Grouping "Griffie"
E4. BusinessObject "Raadscommissie" (di dalam E3)
E5. BusinessObject "Vergadering" (di dalam E3)
E6. BusinessObject "Agendapunt" (di dalam E3)
E7. BusinessObject "Raadsstuk" (di dalam E3)
E8. BusinessObject "Dossier" (di dalam E3)
E9. BusinessObject "Stemming" (di dalam E3)
E10. BusinessObject "Raadslid" (di dalam E3)
E11. BusinessObject "Collegelid" (di dalam E3)
E12. BusinessObject "Indiener" (di dalam E3)
E13. BusinessObject "Aanwezige Deelnemer" (di dalam E3)
E14. BusinessObject "Rechtspersoon"
E15. BusinessObject "NatuurlijkPersoon"

Hubungan:
R1. Association dengan isDirected=true dari E10 ke E4 "is lid van"
R2. Specialization dari E10 ke E1
R3. Association dengan isDirected=true dari E10 ke E13 "is"
R4. Association dengan isDirected=true dari E13 ke E15 "is"
R5. Association dengan isDirected=true dari E13 ke E11 "is"
R6. Association dengan isDirected=true dari E4 ke E5 "heeft"
R7. Association dengan isDirected=true dari E12 ke E7 "heeft"
R8. Association dengan isDirected=true dari E12 ke E11 "is"
R9. Association dengan isDirected=true dari E12 ke E14 "is"
R10. Association dengan isDirected=true dari E12 ke E10 "is"
R11. Association dengan isDirected=true dari E9 ke E6 "hoort bij"
R12. Association dengan isDirected=true dari E9 ke E7 "betreft"
R13. Association dengan isDirected=true dari E7 ke E5 "wordt behandeld in"
R14. Association dengan isDirected=true dari E7 ke E6 "behandelt"
R15. Association dengan isDirected=true dari E8 ke E7 "hoort bij"
R16. Association dengan isDirected=true dari E5 ke E13
R17. Association dengan isDirected=true dari E5 ke E6 "heeft"
R18. Association dengan isDirected=true dari E5 ke E7 "heeft verslag"
R19. Association dengan isDirected=true dari E5 ke E2 "betreft"
R20. Specialization dari E11 ke E1
R21. Association dengan isDirected=true dari E2 ke E6 "betreft"
