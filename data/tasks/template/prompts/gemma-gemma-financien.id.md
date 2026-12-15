Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 36 elemen dan 53 hubungan.
Judul: Financien

Elemen:
E1. Grouping "Financien"
E2. BusinessObject "Werkorder" (di dalam E1)
E3. BusinessObject "Applicatie"
E4. BusinessObject "Batch" (di dalam E1)
E5. BusinessObject "Batchregel" (di dalam E1)
E6. BusinessObject "Activa" (di dalam E1)
E7. BusinessObject "Product" (di dalam E1)
E8. BusinessObject "Opdrachtgever" (di dalam E1)
E9. BusinessObject "Doelstelling" (di dalam E1)
E10. BusinessObject "Bankafschrift" (di dalam E1)
E11. BusinessObject "Begrotingregel" (di dalam E1)
E12. BusinessObject "Opdrachtnemer" (di dalam E1)
E13. BusinessObject "Hoofdrekening" (di dalam E1)
E14. BusinessObject "Mutatie" (di dalam E1)
E15. BusinessObject "Begroting" (di dalam E1)
E16. BusinessObject "Kostenplaats" (di dalam E1)
E17. BusinessObject "Hoofdstuk" (di dalam E1)
E18. BusinessObject "Rechtspersoon"
E19. BusinessObject "Debiteur" (di dalam E1)
E20. BusinessObject "Factuur" (di dalam E1)
E21. BusinessObject "Bankrekening" (di dalam E1)
E22. BusinessObject "Inkooporder" (di dalam E1)
E23. BusinessObject "Betaling"
E24. BusinessObject "Subsidie"
E25. BusinessObject "Periode"
E26. BusinessObject "Vastgoedobject"
E27. BusinessObject "Functie"
E28. BusinessObject "Zakelijk Recht"
E29. BusinessObject "Aanvraag Inkooporder"
E30. BusinessObject "Leverancier"
E31. BusinessObject "OrganisatorischeEenheid"
E32. BusinessObject "Werkbon"
E33. BusinessObject "Project"
E34. BusinessObject "Contract"
E35. BusinessObject "Programma"
E36. BusinessObject "Verplichting WMO Jeugd"

Hubungan:
R1. Association dengan isDirected=true dari E13 ke E2 "heeft"
R2. Association dengan isDirected=true dari E13 ke E6 "heeft"
R3. Association dengan isDirected=true dari E13 ke E16 "heeft"
R4. Association dengan isDirected=true dari E13 ke E13 "valt binnen"
R5. Association dengan isDirected=true dari E16 ke E12 "is budgetverantwoordelijk"
R6. Association dengan isDirected=true dari E16 ke E22 "heeft"
R7. Association dengan isDirected=true dari E16 ke E2 "heeft"
R8. Association dengan isDirected=true dari E16 ke E26 "heeft"
R9. Association dengan isDirected=true dari E8 ke E7 "is opdrachtgever"
R10. Association dengan isDirected=true dari E8 ke E27 "uitgevoerd door"
R11. Association dengan isDirected=true dari E7 ke E16 "heeft"
R12. Association dengan isDirected=true dari E9 ke E7 "heeft"
R13. Association dengan isDirected=true dari E9 ke E8 "is opdrachtgever"
R14. Association dengan isDirected=true dari E4 ke E5 "heeft"
R15. Association dengan isDirected=true dari E5 ke E14 "leidt tot"
R16. Association dengan isDirected=true dari E14 ke E13 "van"
R17. Association dengan isDirected=true dari E14 ke E16 "heeft betrekking op"
R18. Association dengan isDirected=true dari E14 ke E13 "naar"
R19. Association dengan isDirected=true dari E12 ke E27 "uitgevoerd door"
R20. Association dengan isDirected=true dari E12 ke E7 "is opdrachtnemer"
R21. Association dengan isDirected=true dari E19 ke E20 "heeft"
R22. Specialization dari E19 ke E18
R23. Association dengan isDirected=true dari E20 ke E14 "leidt tot"
R24. Association dengan isDirected=true dari E20 ke E30 "crediteur"
R25. Association dengan isDirected=true dari E20 ke E16 "schrijft op"
R26. Association dengan isDirected=true dari E20 ke E22 "gedekt via"
R27. Association dengan isDirected=true dari E10 ke E14 "leidt tot"
R28. Association dengan isDirected=true dari E21 ke E23 "van"
R29. Association dengan isDirected=true dari E21 ke E10 "heeft"
R30. Association dengan isDirected=true dari E21 ke E23 "naar"
R31. Association dengan isDirected=true dari E11 ke E17 "betreft"
R32. Association dengan isDirected=true dari E11 ke E9 "betreft"
R33. Association dengan isDirected=true dari E11 ke E13 "betreft"
R34. Association dengan isDirected=true dari E11 ke E16 "betreft"
R35. Association dengan isDirected=true dari E11 ke E7 "betreft"
R36. Association dengan isDirected=true dari E17 ke E9 "heeft"
R37. Association dengan isDirected=true dari E17 ke E25 "binnen"
R38. Association dengan isDirected=true dari E15 ke E25 "valt binnen"
R39. Association dengan isDirected=true dari E15 ke E11 "heeft"
R40. Association dengan isDirected=true dari E22 ke E34 "betreft"
R41. Association dengan isDirected=true dari E22 ke E22 "oorspronkelijk"
R42. Association dengan isDirected=true dari E22 ke E30 "verplichting aan"
R43. Association dengan isDirected=true dari E22 ke E32 "hoort bij"
R44. Association dengan isDirected=true dari E22 ke E22 "gerelateerd"
R45. Association dengan isDirected=true dari E22 ke E13 "wordt geschreven op"
R46. Association dengan isDirected=true dari E3 ke E4 "heeft herkomst"
R47. Association dengan isDirected=true dari E24 ke E16 "heeft"
R48. Association dengan isDirected=true dari E28 ke E16 "heeft"
R49. Association dengan isDirected=true dari E31 ke E16 "heeft"
R50. Association dengan isDirected=true dari E33 ke E16 "heeft"
R51. Association dengan isDirected=true dari E35 ke E16 "heeft"
R52. Specialization dari E36 ke E22
R53. Association dengan isDirected=true dari E29 ke E22 "mondt uit in"
