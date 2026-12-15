Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 45 elemen dan 59 hubungan.
Judul: Sociaal Domein Generiek

Elemen:
E1. BusinessObject "Toewijzing"
E2. BusinessObject "Declaratie"
E3. BusinessObject "Tarief"
E4. BusinessObject "Verplichting WMO Jeugd"
E5. BusinessObject "Levering"
E6. BusinessObject "Rechtspersoon"
E7. BusinessObject "AOM_AanvraagWmoJeugd"
E8. BusinessObject "Verzoek om Toewijzing"
E9. BusinessObject "Contract"
E10. BusinessObject "NatuurlijkPersoon"
E11. Grouping "Sociaal Domein Generiek"
E12. BusinessObject "Sociale Groep" (di dalam E11)
E13. BusinessObject "Sociale Relatie" (di dalam E11)
E14. BusinessObject "Leverancier" (di dalam E11)
E15. BusinessObject "Nummeraanduiding"
E16. BusinessObject "Huishouden" (di dalam E11)
E17. BusinessObject "Relatie" (di dalam E11)
E18. BusinessObject "Clientbegeleider" (di dalam E11)
E19. BusinessObject "Informering"
E20. BusinessObject "Incident" (di dalam E11)
E21. BusinessObject "Profiel" (di dalam E11)
E22. BusinessObject "Client" (di dalam E11)
E23. BusinessObject "Gezagsverhouding" (di dalam E11)
E24. BusinessObject "Gerechtelijke uitspraak" (di dalam E11)
E25. BusinessObject "NietNatuurlijkPersoon"
E26. BusinessObject "IngeschrevenPersoon"
E27. BusinessObject "Doelgroep"
E28. BusinessObject "Inkomstenverhouding"
E29. BusinessObject "Inkomensvoorziening"
E30. BusinessObject "Zorgelijke Situatie"
E31. BusinessObject "Tegenprestatie"
E32. BusinessObject "Vermogenscomponent"
E33. BusinessObject "Traject"
E34. BusinessObject "Fraudegegevens"
E35. BusinessObject "Beschikking"
E36. BusinessObject "Regeling"
E37. BusinessObject "Team"
E38. BusinessObject "Uitstroom"
E39. BusinessObject "SociaalTeamDossier"
E40. BusinessObject "Leefsituatie"
E41. BusinessObject "Schuldhulptraject"
E42. BusinessObject "Bankrekening"
E43. BusinessObject "Score"
E44. BusinessObject "Participatiedossier"
E45. BusinessObject "Medewerker"

Hubungan:
R1. Association dengan isDirected=true dari E13 ke E10 "heeft"
R2. Association dengan isDirected=true dari E20 ke E19 "informering"
R3. Association dengan isDirected=true dari E23 ke E26 "betreft"
R4. Association dengan isDirected=true dari E24 ke E23 "basis van"
R5. Association dengan isDirected=true dari E21 ke E28 "bevat"
R6. Association dengan isDirected=true dari E21 ke E32 "bevat"
R7. Association dengan isDirected=true dari E22 ke E29 "Voorziening Bijstandspartij"
R8. Association dengan isDirected=true dari E22 ke E29 "heeft voorziening"
R9. Association dengan isDirected=true dari E22 ke E39 "heeft"
R10. Association dengan isDirected=true dari E22 ke E27 "valt binnen doelgroep"
R11. Association dengan isDirected=true dari E22 ke E40 "heeft financiele situatie"
R12. Association dengan isDirected=true dari E22 ke E42 "bezit"
R13. Specialization dari E22 ke E26
R14. Association dengan isDirected=true dari E22 ke E21 "heeft"
R15. Association dengan isDirected=true dari E22 ke E44 "heeft"
R16. Association dengan isDirected=true dari E22 ke E43 "heeft"
R17. Association dengan isDirected=true dari E22 ke E38 "heeft uitstroomreden"
R18. Association dengan isDirected=true dari E22 ke E17 "heeft relatie"
R19. Association dengan isDirected=true dari E22 ke E33 "heeft participatietraject"
R20. Association dengan isDirected=true dari E22 ke E34 "heeft fraudegegevens"
R21. Association dengan isDirected=true dari E22 ke E29 "is partner van"
R22. Association dengan isDirected=true dari E22 ke E31 "levert tegenprestatie"
R23. Association dengan isDirected=true dari E22 ke E41 "heeft traject"
R24. Association dengan isDirected=true dari E22 ke E16 "maakt onderdeel uit van"
R25. Association dengan isDirected=true dari E22 ke E36 "heeft regeling"
R26. Specialization dari E14 ke E6
R27. Association dengan isDirected=true dari E14 ke E5 "leverde prestatie"
R28. Association dengan isDirected=true dari E14 ke E9 "heeft"
R29. Association dengan isDirected=true dari E18 ke E39 "heeft"
R30. Association dengan isDirected=true dari E18 ke E35 "geeft af"
R31. Specialization dari E18 ke E45
R32. Association dengan isDirected=true dari E18 ke E22 "ondersteunt client"
R33. Association dengan isDirected=true dari E18 ke E29
R34. Association dengan isDirected=true dari E18 ke E33 "begeleidt"
R35. Association dengan isDirected=true dari E18 ke E37 "maakt onderdeel uit van"
R36. Association dengan isDirected=true dari E17 ke E16 "maakt onderdeel van"
R37. Specialization dari E17 ke E10
R38. Association dengan isDirected=true dari E16 ke E15 "heeft als adres"
R39. Association dengan isDirected=true dari E10 ke E12 "maakt deel uit van"
R40. Association dengan isDirected=true dari E10 ke E16 "maakt onderdeel uit van"
R41. Association dengan isDirected=true dari E30 ke E20 "berust op"
R42. Association dengan isDirected=true dari E26 ke E23 "gezaghebbende"
R43. Association dengan isDirected=true dari E25 ke E23 "gezaghebbende"
R44. Association dengan isDirected=true dari E5 ke E22 "prestatie voor"
R45. Association dengan isDirected=true dari E3 ke E14 "heeft"
R46. Association dengan isDirected=true dari E8 ke E22 "betreft"
R47. Association dengan isDirected=true dari E8 ke E14 "leverancier"
R48. Association dengan isDirected=true dari E4 ke E22 "heeft"
R49. Association dengan isDirected=true dari E4 ke E14 "Verplichting aan"
R50. Association dari E2 ke E22 "betreft"
R51. Association dengan isDirected=true dari E2 ke E14 "Ingediend door"
R52. Association dengan isDirected=true dari E1 ke E22 "betreft"
R53. Association dengan isDirected=true dari E1 ke E14 "levert voorziening"
R54. Association dengan isDirected=true dari E39 ke E17 "heeft betrokkenen"
R55. Association dengan isDirected=true dari E35 ke E22
R56. Association dengan isDirected=true dari E35 ke E22 "betreft"
R57. Association dengan isDirected=true dari E44 ke E18
R58. Association dengan isDirected=true dari E41 ke E22 "heeft traject"
R59. Association dengan isDirected=true dari E7 ke E22 "heeft"
