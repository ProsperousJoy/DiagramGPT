Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 54 elemen dan 55 hubungan.
Judul: Beheer Openbare Ruimte

Elemen:
E1. BusinessObject "Medewerker"
E2. Grouping "Beheer Openbare Ruimte"
E3. BusinessObject "Leidingelement" (di dalam E2)
E4. BusinessObject "Installatie" (di dalam E2)
E5. BusinessObject "Schouwronde" (di dalam E2)
E6. BusinessObject "Logboek" (di dalam E2)
E7. BusinessObject "Tunnelobject" (di dalam E2)
E8. BusinessObject "Groenobject" (di dalam E2)
E9. BusinessObject "Plan"
E10. BusinessObject "Omgevingsvergunning" (di dalam E2)
E11. BusinessObject "Kunstwerk" (di dalam E2)
E12. BusinessObject "FunctioneelGebied" (di dalam E2)
E13. BusinessObject "Melding" (di dalam E2)
E14. BusinessObject "Terreindeel" (di dalam E2)
E15. BusinessObject "Leiding" (di dalam E2)
E16. BusinessObject "Meubilair" (di dalam E2)
E17. BusinessObject "Document"
E18. BusinessObject "Proces-verbaal-MOOR-melding" (di dalam E2)
E19. BusinessObject "Weginrichtingsobject" (di dalam E2)
E20. BusinessObject "Bak" (di dalam E2)
E21. BusinessObject "Mast" (di dalam E2)
E22. BusinessObject "Beheerobject" (di dalam E2)
E23. BusinessObject "Bouwwerk" (di dalam E2)
E24. BusinessObject "Paal" (di dalam E2)
E25. BusinessObject "Areaal" (di dalam E2)
E26. BusinessObject "Verlichtingsobject" (di dalam E2)
E27. BusinessObject "Scheiding" (di dalam E2)
E28. BusinessObject "Waterinrichtingsobject" (di dalam E2)
E29. BusinessObject "MOOR-melding" (di dalam E2)
E30. BusinessObject "Vegetatieobject" (di dalam E2)
E31. BusinessObject "Bord" (di dalam E2)
E32. BusinessObject "Verhardingsobject" (di dalam E2)
E33. BusinessObject "Overbruggingsobject" (di dalam E2)
E34. BusinessObject "Kast" (di dalam E2)
E35. BusinessObject "Waterobject" (di dalam E2)
E36. BusinessObject "Put" (di dalam E2)
E37. BusinessObject "Uitvoerder Graafwerkzaamheden" (di dalam E2)
E38. BusinessObject "Grondbeheerder" (di dalam E2)
E39. BusinessObject "Opbreking" (di dalam E2)
E40. BusinessObject "Geo-Object" (di dalam E2)
E41. BusinessObject "Kwaliteitscatalogus Openbare Ruimte" (di dalam E2)
E42. BusinessObject "Kwaliteitskenmerken" (di dalam E2)
E43. BusinessObject "Sensor" (di dalam E2)
E44. BusinessObject "KadastraleMutatie" (di dalam E2)
E45. BusinessObject "Onderhoud" (di dalam E2)
E46. BusinessObject "Wijk"
E47. BusinessObject "Rechtspersoon"
E48. BusinessObject "Pand"
E49. BusinessObject "ZakelijkRecht"
E50. BusinessObject "Verkeerstelling"
E51. BusinessObject "Buurt"
E52. BusinessObject "NatuurlijkPersoon"
E53. BusinessObject "KadastraleOnroerendeZaak"
E54. BusinessObject "Leverancier"

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E13 "heeft"
R2. Association dengan isDirected=true dari E13 ke E1 "uitvoerder"
R3. Association dengan isDirected=true dari E13 ke E41 "conform"
R4. Association dengan isDirected=true dari E13 ke E22 "betreft"
R5. Association dengan isDirected=true dari E13 ke E54 "uitvoerder"
R6. Association dengan isDirected=true dari E13 ke E1 "melder"
R7. Association dengan isDirected=true dari E13 ke E52 "melder"
R8. Association dengan isDirected=true dari E25 ke E46 "valt binnen"
R9. Association dengan isDirected=true dari E25 ke E51 "ligt in"
R10. Association dengan isDirected=true dari E25 ke E5 "binnen"
R11. Specialization dari E3 ke E22
R12. Association dengan isDirected=true dari E22 ke E6 "heeft"
R13. Specialization dari E4 ke E22
R14. Association dengan isDirected=true dari E6 ke E13 "bevat"
R15. Association dengan isDirected=true dari E40 ke E22 "verwijst naar"
R16. Specialization dari E7 ke E22
R17. Specialization dari E8 ke E22
R18. Specialization dari E11 ke E22
R19. Specialization dari E12 ke E22
R20. Specialization dari E14 ke E22
R21. Specialization dari E15 ke E22
R22. Specialization dari E16 ke E22
R23. Association dengan isDirected=true dari E43 ke E50 "gegenereerd door"
R24. Specialization dari E43 ke E22
R25. Specialization dari E19 ke E22
R26. Specialization dari E20 ke E22
R27. Specialization dari E21 ke E22
R28. Specialization dari E23 ke E22
R29. Specialization dari E24 ke E22
R30. Specialization dari E26 ke E22
R31. Specialization dari E27 ke E22
R32. Specialization dari E28 ke E22
R33. Specialization dari E30 ke E22
R34. Specialization dari E31 ke E22
R35. Specialization dari E32 ke E22
R36. Specialization dari E33 ke E22
R37. Specialization dari E34 ke E22
R38. Specialization dari E35 ke E22
R39. Specialization dari E36 ke E22
R40. Association dengan isDirected=true dari E29 ke E10 "verplicht tot"
R41. Association dengan isDirected=true dari E29 ke E39 "betreft"
R42. Association dengan isDirected=true dari E29 ke E18 "betreft"
R43. Association dengan isDirected=true dari E18 ke E17 "heeft"
R44. Association dengan isDirected=true dari E10 ke E9 "betrekking op"
R45. Specialization dari E37 ke E54
R46. Association dengan isDirected=true dari E37 ke E39 "maakt"
R47. Association dengan isDirected=true dari E37 ke E29 "doet"
R48. Specialization dari E37 ke E38
R49. Association dengan isDirected=true dari E44 ke E53 "betreft"
R50. Association dengan isDirected=true dari E44 ke E49 "heeft betrekking op"
R51. Specialization dari E38 ke E47
R52. Association dengan isDirected=true dari E1 ke E5 "voert uit"
R53. Association dengan isDirected=true dari E1 ke E18 "verleent"
R54. Association dengan isDirected=true dari E47 ke E44 "betrokkenen"
R55. Specialization dari E48 ke E40
