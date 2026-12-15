Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 46 hubungan.
Judul: Omgevingswet

Elemen:
E1. Grouping "Omgevingswet"
E2. BusinessObject "Gebiedsaanwijzing" (di dalam E1)
E3. BusinessObject "Omgevingswaarderegel" (di dalam E1)
E4. BusinessObject "Omgevingsnorm" (di dalam E1)
E5. BusinessObject "Instructieregel" (di dalam E1)
E6. BusinessObject "Omgevingswaarde" (di dalam E1)
E7. BusinessObject "RegelVoorIedereen" (di dalam E1)
E8. BusinessObject "Normwaarde" (di dalam E1)
E9. BusinessObject "Norm" (di dalam E1)
E10. BusinessObject "Activiteit" (di dalam E1)
E11. BusinessObject "Locatie"
E12. BusinessObject "Juridische Regel" (di dalam E1)
E13. BusinessObject "Maatregelen" (di dalam E1)
E14. BusinessObject "Toepasbare Regel" (di dalam E1)
E15. BusinessObject "Idealisatie" (di dalam E1)
E16. BusinessObject "Omgevingsdocument" (di dalam E1)
E17. BusinessObject "Conclusie" (di dalam E1)
E18. BusinessObject "Indieningsvereisten" (di dalam E1)
E19. BusinessObject "Uitvoeringsregel" (di dalam E1)
E20. BusinessObject "Rechtspersoon"
E21. BusinessObject "Initiatiefnemer" (di dalam E1)
E22. BusinessObject "Bevoegd Gezag" (di dalam E1)
E23. BusinessObject "Gemachtigde" (di dalam E1)
E24. BusinessObject "Verzoek" (di dalam E1)
E25. BusinessObject "Uitvoerende instantie" (di dalam E1)
E26. BusinessObject "Projectlocatie" (di dalam E1)
E27. BusinessObject "Project" (di dalam E1)
E28. BusinessObject "Medewerker"
E29. BusinessObject "Zaak"

Hubungan:
R1. Association dengan isDirected=true dari E14 ke E12 "komt voort uit"
R2. Association dengan isDirected=true dari E14 ke E10 "betreft"
R3. Association dengan isDirected=true dari E14 ke E19 "heeft"
R4. Association dengan isDirected=true dari E14 ke E11 "betreft"
R5. Specialization dari E18 ke E14
R6. Specialization dari E17 ke E14
R7. Specialization dari E13 ke E14
R8. Association dengan isDirected=true dari E27 ke E26 "heeft"
R9. Association dengan isDirected=true dari E26 ke E11 "betreft"
R10. Association dengan isDirected=true dari E24 ke E27 "betreft"
R11. Association dengan isDirected=true dari E24 ke E22 "verantwoordelijke"
R12. Association dengan isDirected=true dari E24 ke E26 "betreft"
R13. Association dengan isDirected=true dari E24 ke E10 "betreft"
R14. Association dengan isDirected=true dari E24 ke E11 "betreft"
R15. Association dengan isDirected=true dari E24 ke E24 "betreft eerder verzoek"
R16. Association dengan isDirected=true dari E24 ke E29 "leidt tot"
R17. Association dengan isDirected=true dari E24 ke E25 "behandelaar"
R18. Association dengan isDirected=true dari E23 ke E24 "dient in"
R19. Association dengan isDirected=true dari E23 ke E21 "is gemachtigd door"
R20. Specialization dari E23 ke E20
R21. Association dengan isDirected=true dari E21 ke E24 "heeft als verantwoordelijke"
R22. Specialization dari E21 ke E20
R23. Association dengan isDirected=true dari E16 ke E15 "heeft idealisatie"
R24. Association dengan isDirected=true dari E12 ke E11 "werkingsgebied"
R25. Association dengan isDirected=true dari E12 ke E10 "geldt voor"
R26. Association dengan isDirected=true dari E12 ke E15 "heeft idealisatie"
R27. Association dengan isDirected=true dari E10 ke E11 "is verbonden met"
R28. Association dengan isDirected=true dari E10 ke E10 "gerelateerde activiteit"
R29. Association dengan isDirected=true dari E10 ke E10 "bovenliggende activiteit"
R30. Specialization dari E22 ke E20
R31. Association dengan isDirected=true dari E7 ke E4 "beschrijft norm"
R32. Specialization dari E7 ke E12
R33. Association dengan isDirected=true dari E7 ke E10 "beschrijft activiteit"
R34. Association dengan isDirected=true dari E7 ke E2 "beschrijft gebiedsaanwijzing"
R35. Association dengan isDirected=true dari E5 ke E2 "beschrijft gebiedsaanwijzing"
R36. Specialization dari E5 ke E12
R37. Specialization dari E3 ke E12
R38. Association dengan isDirected=true dari E3 ke E6 "beschrijft"
R39. Association dengan isDirected=true dari E3 ke E4 "beschrijft"
R40. Specialization dari E6 ke E9
R41. Association dengan isDirected=true dari E9 ke E8 "bevat"
R42. Association dengan isDirected=true dari E2 ke E11 "verwijst naar"
R43. Specialization dari E4 ke E9
R44. Association dengan isDirected=true dari E8 ke E11 "geldt voor"
R45. Association dengan isDirected=true dari E29 ke E27 "betreft"
R46. Association dengan isDirected=true dari E28 ke E25 "werkt bij"
