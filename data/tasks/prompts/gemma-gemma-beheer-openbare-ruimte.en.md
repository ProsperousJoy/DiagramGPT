Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 54 elements and 55 relationships.
Title: Beheer Openbare Ruimte

Elements:
E1. BusinessObject "Medewerker"
E2. Grouping "Beheer Openbare Ruimte"
E3. BusinessObject "Leidingelement" (inside E2)
E4. BusinessObject "Installatie" (inside E2)
E5. BusinessObject "Schouwronde" (inside E2)
E6. BusinessObject "Logboek" (inside E2)
E7. BusinessObject "Tunnelobject" (inside E2)
E8. BusinessObject "Groenobject" (inside E2)
E9. BusinessObject "Plan"
E10. BusinessObject "Omgevingsvergunning" (inside E2)
E11. BusinessObject "Kunstwerk" (inside E2)
E12. BusinessObject "FunctioneelGebied" (inside E2)
E13. BusinessObject "Melding" (inside E2)
E14. BusinessObject "Terreindeel" (inside E2)
E15. BusinessObject "Leiding" (inside E2)
E16. BusinessObject "Meubilair" (inside E2)
E17. BusinessObject "Document"
E18. BusinessObject "Proces-verbaal-MOOR-melding" (inside E2)
E19. BusinessObject "Weginrichtingsobject" (inside E2)
E20. BusinessObject "Bak" (inside E2)
E21. BusinessObject "Mast" (inside E2)
E22. BusinessObject "Beheerobject" (inside E2)
E23. BusinessObject "Bouwwerk" (inside E2)
E24. BusinessObject "Paal" (inside E2)
E25. BusinessObject "Areaal" (inside E2)
E26. BusinessObject "Verlichtingsobject" (inside E2)
E27. BusinessObject "Scheiding" (inside E2)
E28. BusinessObject "Waterinrichtingsobject" (inside E2)
E29. BusinessObject "MOOR-melding" (inside E2)
E30. BusinessObject "Vegetatieobject" (inside E2)
E31. BusinessObject "Bord" (inside E2)
E32. BusinessObject "Verhardingsobject" (inside E2)
E33. BusinessObject "Overbruggingsobject" (inside E2)
E34. BusinessObject "Kast" (inside E2)
E35. BusinessObject "Waterobject" (inside E2)
E36. BusinessObject "Put" (inside E2)
E37. BusinessObject "Uitvoerder Graafwerkzaamheden" (inside E2)
E38. BusinessObject "Grondbeheerder" (inside E2)
E39. BusinessObject "Opbreking" (inside E2)
E40. BusinessObject "Geo-Object" (inside E2)
E41. BusinessObject "Kwaliteitscatalogus Openbare Ruimte" (inside E2)
E42. BusinessObject "Kwaliteitskenmerken" (inside E2)
E43. BusinessObject "Sensor" (inside E2)
E44. BusinessObject "KadastraleMutatie" (inside E2)
E45. BusinessObject "Onderhoud" (inside E2)
E46. BusinessObject "Wijk"
E47. BusinessObject "Rechtspersoon"
E48. BusinessObject "Pand"
E49. BusinessObject "ZakelijkRecht"
E50. BusinessObject "Verkeerstelling"
E51. BusinessObject "Buurt"
E52. BusinessObject "NatuurlijkPersoon"
E53. BusinessObject "KadastraleOnroerendeZaak"
E54. BusinessObject "Leverancier"

Relationships:
R1. Association with isDirected=true from E5 to E13 "heeft"
R2. Association with isDirected=true from E13 to E1 "uitvoerder"
R3. Association with isDirected=true from E13 to E41 "conform"
R4. Association with isDirected=true from E13 to E22 "betreft"
R5. Association with isDirected=true from E13 to E54 "uitvoerder"
R6. Association with isDirected=true from E13 to E1 "melder"
R7. Association with isDirected=true from E13 to E52 "melder"
R8. Association with isDirected=true from E25 to E46 "valt binnen"
R9. Association with isDirected=true from E25 to E51 "ligt in"
R10. Association with isDirected=true from E25 to E5 "binnen"
R11. Specialization from E3 to E22
R12. Association with isDirected=true from E22 to E6 "heeft"
R13. Specialization from E4 to E22
R14. Association with isDirected=true from E6 to E13 "bevat"
R15. Association with isDirected=true from E40 to E22 "verwijst naar"
R16. Specialization from E7 to E22
R17. Specialization from E8 to E22
R18. Specialization from E11 to E22
R19. Specialization from E12 to E22
R20. Specialization from E14 to E22
R21. Specialization from E15 to E22
R22. Specialization from E16 to E22
R23. Association with isDirected=true from E43 to E50 "gegenereerd door"
R24. Specialization from E43 to E22
R25. Specialization from E19 to E22
R26. Specialization from E20 to E22
R27. Specialization from E21 to E22
R28. Specialization from E23 to E22
R29. Specialization from E24 to E22
R30. Specialization from E26 to E22
R31. Specialization from E27 to E22
R32. Specialization from E28 to E22
R33. Specialization from E30 to E22
R34. Specialization from E31 to E22
R35. Specialization from E32 to E22
R36. Specialization from E33 to E22
R37. Specialization from E34 to E22
R38. Specialization from E35 to E22
R39. Specialization from E36 to E22
R40. Association with isDirected=true from E29 to E10 "verplicht tot"
R41. Association with isDirected=true from E29 to E39 "betreft"
R42. Association with isDirected=true from E29 to E18 "betreft"
R43. Association with isDirected=true from E18 to E17 "heeft"
R44. Association with isDirected=true from E10 to E9 "betrekking op"
R45. Specialization from E37 to E54
R46. Association with isDirected=true from E37 to E39 "maakt"
R47. Association with isDirected=true from E37 to E29 "doet"
R48. Specialization from E37 to E38
R49. Association with isDirected=true from E44 to E53 "betreft"
R50. Association with isDirected=true from E44 to E49 "heeft betrekking op"
R51. Specialization from E38 to E47
R52. Association with isDirected=true from E1 to E5 "voert uit"
R53. Association with isDirected=true from E1 to E18 "verleent"
R54. Association with isDirected=true from E47 to E44 "betrokkenen"
R55. Specialization from E48 to E40
