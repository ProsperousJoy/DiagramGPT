Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 15 hubungan.
Judul: Archief

Elemen:
E1. BusinessObject "Periode"
E2. Grouping "Archief"
E3. BusinessObject "NatuurlijkPersoon"
E4. BusinessObject "Bezoeker" (di dalam E2)
E5. BusinessObject "Aanvraag" (di dalam E2)
E6. BusinessObject "Nadere Toegang" (di dalam E2)
E7. BusinessObject "Archiefstuk" (di dalam E2)
E8. BusinessObject "Depot" (di dalam E2)
E9. BusinessObject "Uitgever" (di dalam E2)
E10. BusinessObject "Archief" (di dalam E2)
E11. BusinessObject "Rechthebbende" (di dalam E2)
E12. BusinessObject "Auteur" (di dalam E2)
E13. BusinessObject "Erfgoed Object"
E14. BusinessObject "Rechtspersoon"
E15. BusinessObject "Document"
E16. BusinessObject "Historisch Persoon"

Hubungan:
R1. Association dengan isDirected=true dari E10 ke E1 "stamt uit"
R2. Association dengan isDirected=true dari E10 ke E11 "heeft"
R3. Specialization dari E11 ke E14
R4. Association dengan isDirected=true dari E7 ke E6 "heeft"
R5. Specialization dari E7 ke E15
R6. Association dengan isDirected=true dari E7 ke E8 "is te vinden in"
R7. Association dengan isDirected=true dari E7 ke E1 "stamt uit"
R8. Association dengan isDirected=true dari E7 ke E10 "is onderdeel van"
R9. Association dengan isDirected=true dari E7 ke E9 "heeft"
R10. Specialization dari E7 ke E13
R11. Specialization dari E12 ke E16
R12. Association dengan isDirected=true dari E5 ke E7 "voor"
R13. Specialization dari E4 ke E3
R14. Association dengan isDirected=true dari E4 ke E5 "doet"
R15. Specialization dari E9 ke E14
