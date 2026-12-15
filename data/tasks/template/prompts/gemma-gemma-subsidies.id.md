Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 18 hubungan.
Judul: Subsidies

Elemen:
E1. Grouping "Subsidies"
E2. BusinessObject "Subsidiebeschikking" (di dalam E1)
E3. BusinessObject "Rapportagemoment" (di dalam E1)
E4. BusinessObject "Document"
E5. BusinessObject "Sector" (di dalam E1)
E6. BusinessObject "Subsidieprogramma" (di dalam E1)
E7. BusinessObject "Taak" (di dalam E1)
E8. BusinessObject "Subsidieaanvraag" (di dalam E1)
E9. BusinessObject "Subsidie" (di dalam E1)
E10. BusinessObject "OrganisatorischeEenheid"
E11. BusinessObject "Zaak"
E12. BusinessObject "Rechtspersoon"
E13. BusinessObject "Medewerker"
E14. BusinessObject "Kostenplaats"

Hubungan:
R1. Association dengan isDirected=true dari E3 ke E4 "heeft"
R2. Association dengan isDirected=true dari E9 ke E14 "heeft"
R3. Association dengan isDirected=true dari E9 ke E11 "heeft"
R4. Association dengan isDirected=true dari E9 ke E7 "heeft"
R5. Association dengan isDirected=true dari E9 ke E3 "heeft"
R6. Association dengan isDirected=true dari E9 ke E13 "behandelaar"
R7. Association dengan isDirected=true dari E9 ke E12 "verstrekker"
R8. Association dengan isDirected=true dari E9 ke E5 "valt binnen"
R9. Association dengan isDirected=true dari E9 ke E4 "heeft"
R10. Association dengan isDirected=true dari E2 ke E9 "betreft"
R11. Association dengan isDirected=true dari E8 ke E9 "betreft"
R12. Association dengan isDirected=true dari E8 ke E2 "mondt uit"
R13. Association dengan isDirected=true dari E6 ke E10 "verantwoordelijk voor"
R14. Association dengan isDirected=true dari E6 ke E9 "gaat over"
R15. Association dengan isDirected=true dari E7 ke E12 "projectleider"
R16. Association dengan isDirected=true dari E12 ke E9 "aanvrager"
R17. Association dengan isDirected=true dari E12 ke E3 "projectleider"
R18. Association dengan isDirected=true dari E13 ke E9 "aanvrager"
