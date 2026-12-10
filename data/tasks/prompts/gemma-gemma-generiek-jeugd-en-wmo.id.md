Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 40 hubungan.
Judul: Generiek Jeugd en Wmo

Elemen:
E1. BusinessObject "Leverancier"
E2. Grouping "Generiek Jeugd en Wmo"
E3. BusinessObject "Levering" (di dalam E2)
E4. BusinessObject "PGB-Toekenning" (di dalam E2)
E5. BusinessObject "Melding Eigen bijdrage" (di dalam E2)
E6. BusinessObject "Beperking" (di dalam E2)
E7. BusinessObject "Declaratie" (di dalam E2)
E8. BusinessObject "Toewijzing" (di dalam E2)
E9. BusinessObject "Score" (di dalam E2)
E10. BusinessObject "Leefgebied" (di dalam E2)
E11. BusinessObject "Beschikte Voorziening" (di dalam E2)
E12. BusinessObject "Voorziening" (di dalam E2)
E13. BusinessObject "Zelfredzaamheidmatrix" (di dalam E2)
E14. BusinessObject "Beschikking" (di dalam E2)
E15. BusinessObject "Contract"
E16. BusinessObject "Tarief" (di dalam E2)
E17. BusinessObject "Verzoek om Toewijzing" (di dalam E2)
E18. BusinessObject "Inkooporder"
E19. BusinessObject "AOM_AanvraagWmoJeugd" (di dalam E2)
E20. BusinessObject "Verplichting WMO Jeugd" (di dalam E2)
E21. BusinessObject "Team" (di dalam E2)
E22. BusinessObject "AanvraagOfMelding"
E23. BusinessObject "Clientbegeleider"
E24. BusinessObject "Client"

Hubungan:
R1. Association dengan isDirected=true dari E16 ke E1 "heeft"
R2. Association dengan isDirected=true dari E12 ke E16 "heeft"
R3. Association dengan isDirected=true dari E17 ke E12 "betreft"
R4. Association dengan isDirected=true dari E17 ke E14 "leidt tot"
R5. Association dengan isDirected=true dari E17 ke E24 "betreft"
R6. Association dengan isDirected=true dari E17 ke E1 "leverancier"
R7. Association dengan isDirected=true dari E14 ke E24
R8. Association dengan isDirected=true dari E14 ke E11 "heeft voorzieningen"
R9. Association dengan isDirected=true dari E14 ke E24 "betreft"
R10. Association dengan isDirected=true dari E14 ke E8 "toewijzing"
R11. Association dengan isDirected=true dari E9 ke E10 "score bij leeggebied"
R12. Association dengan isDirected=true dari E11 ke E12 "is voorziening"
R13. Association dengan isDirected=true dari E11 ke E8 "Toegewezen Product"
R14. Association dari E8 ke E7 "is op basis van"
R15. Association dengan isDirected=true dari E8 ke E24 "betreft"
R16. Association dengan isDirected=true dari E8 ke E1 "levert voorziening"
R17. Association dengan isDirected=true dari E19 ke E24 "heeft"
R18. Association dengan isDirected=true dari E19 ke E14 "leidt_tot"
R19. Specialization dari E19 ke E22
R20. Association dengan isDirected=true dari E5 ke E14 "betreft"
R21. Association dengan isDirected=true dari E6 ke E14 "is gebaseerd op"
R22. Association dengan isDirected=true dari E3 ke E8 "geleverde zorg"
R23. Association dengan isDirected=true dari E3 ke E14 "geleverde prestatie"
R24. Association dengan isDirected=true dari E3 ke E24 "prestatie voor"
R25. Association dengan isDirected=true dari E3 ke E12 "voorziening"
R26. Association dari E7 ke E14 "is voor"
R27. Association dari E7 ke E24 "betreft"
R28. Association dengan isDirected=true dari E7 ke E1 "Ingediend door"
R29. Association dengan isDirected=true dari E20 ke E1 "Verplichting aan"
R30. Association dengan isDirected=true dari E20 ke E19
R31. Specialization dari E20 ke E18
R32. Association dengan isDirected=true dari E20 ke E24 "heeft"
R33. Association dengan isDirected=true dari E20 ke E11
R34. Association dengan isDirected=true dari E13 ke E10 "onderkent leefgebiieden"
R35. Association dengan isDirected=true dari E4 ke E11 "betreft"
R36. Association dengan isDirected=true dari E1 ke E3 "leverde prestatie"
R37. Association dengan isDirected=true dari E15 ke E16 "bevat"
R38. Association dengan isDirected=true dari E24 ke E9 "heeft"
R39. Association dengan isDirected=true dari E23 ke E21 "maakt onderdeel uit van"
R40. Association dengan isDirected=true dari E23 ke E14 "geeft af"
