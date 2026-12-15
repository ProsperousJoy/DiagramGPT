Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 28 elemen dan 33 hubungan.
Judul: Vastgoed

Elemen:
E1. BusinessObject "KadastraleOnroerendeZaak"
E2. BusinessObject "Leverancier"
E3. BusinessObject "KadastraalPerceel"
E4. BusinessObject "Pand"
E5. BusinessObject "Inkooporder"
E6. BusinessObject "Rechtspersoon"
E7. Grouping "Vastgoed"
E8. BusinessObject "CultuurOnbebouwd" (di dalam E7)
E9. BusinessObject "Verblijfsobject"
E10. BusinessObject "Verhuurbaar Eenheid" (di dalam E7)
E11. BusinessObject "Vastgoedobject" (di dalam E7)
E12. BusinessObject "Vastgoed Contract" (di dalam E7)
E13. BusinessObject "Eigenaar" (di dalam E7)
E14. BusinessObject "Werkbon" (di dalam E7)
E15. BusinessObject "Huurder" (di dalam E7)
E16. BusinessObject "Aanbesteding Vastgoed" (di dalam E7)
E17. BusinessObject "Pachter" (di dalam E7)
E18. BusinessObject "Zakelijk Recht" (di dalam E7)
E19. BusinessObject "WOZ-object"
E20. BusinessObject "MJOP" (di dalam E7)
E21. BusinessObject "LocatieaanduidingWozObject" (di dalam E7)
E22. BusinessObject "Inspectie" (di dalam E7)
E23. BusinessObject "Gebruiksdoel" (di dalam E7)
E24. BusinessObject "Aanbesteding"
E25. BusinessObject "ZakelijkRecht"
E26. BusinessObject "Nummeraanduiding"
E27. BusinessObject "Kostenplaats"
E28. BusinessObject "GebouwdObject"

Hubungan:
R1. Association dengan isDirected=true dari E11 ke E12 "heeft"
R2. Association dengan isDirected=true dari E11 ke E1 "betreft"
R3. Association dengan isDirected=true dari E11 ke E3 "betreft"
R4. Association dengan isDirected=true dari E11 ke E18 "betreft"
R5. Association dengan isDirected=true dari E11 ke E10 "heeft"
R6. Association dengan isDirected=true dari E11 ke E4 "betreft"
R7. Association dengan isDirected=true dari E11 ke E22 "betreft"
R8. Association dengan isDirected=true dari E12 ke E6 "heeft"
R9. Association dengan isDirected=true dari E22 ke E20 "leidt tot"
R10. Association dengan isDirected=true dari E10 ke E12 "heeft"
R11. Association dengan isDirected=true dari E18 ke E17 "pacht"
R12. Specialization dari E18 ke E25
R13. Association dengan isDirected=true dari E18 ke E27 "heeft"
R14. Association dengan isDirected=true dari E18 ke E13 "heeft eigenaar"
R15. Association dengan isDirected=true dari E14 ke E11 "betreft"
R16. Association dengan isDirected=true dari E20 ke E11 "betreft"
R17. Association dengan isDirected=true dari E20 ke E14 "gerealiseerd door"
R18. Specialization dari E13 ke E6
R19. Specialization dari E17 ke E6
R20. Association dengan isDirected=true dari E15 ke E18 "heeft huurrecht"
R21. Specialization dari E15 ke E6
R22. Association dengan isDirected=true dari E21 ke E19 "heeft"
R23. Specialization dari E16 ke E24
R24. Association dengan isDirected=true dari E16 ke E14 "uitvoering van"
R25. Association dengan isDirected=true dari E1 ke E8 "heeft"
R26. Association dengan isDirected=true dari E4 ke E11 "heeft"
R27. Association dengan isDirected=true dari E27 ke E11 "heeft"
R28. Association dengan isDirected=true dari E9 ke E11 "heeft"
R29. Association dengan isDirected=true dari E26 ke E21 "verwijst naar"
R30. Association dengan isDirected=true dari E28 ke E23 "heeft"
R31. Association dengan isDirected=true dari E2 ke E14 "voert werk uit conform"
R32. Association dengan isDirected=true dari E2 ke E16 "heeft gekwalificeerd"
R33. Association dengan isDirected=true dari E5 ke E14 "hoort bij"
