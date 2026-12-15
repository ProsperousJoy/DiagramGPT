Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 45 elements and 59 relationships.
Title: Sociaal Domein Generiek

Elements:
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
E12. BusinessObject "Sociale Groep" (inside E11)
E13. BusinessObject "Sociale Relatie" (inside E11)
E14. BusinessObject "Leverancier" (inside E11)
E15. BusinessObject "Nummeraanduiding"
E16. BusinessObject "Huishouden" (inside E11)
E17. BusinessObject "Relatie" (inside E11)
E18. BusinessObject "Clientbegeleider" (inside E11)
E19. BusinessObject "Informering"
E20. BusinessObject "Incident" (inside E11)
E21. BusinessObject "Profiel" (inside E11)
E22. BusinessObject "Client" (inside E11)
E23. BusinessObject "Gezagsverhouding" (inside E11)
E24. BusinessObject "Gerechtelijke uitspraak" (inside E11)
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

Relationships:
R1. Association with isDirected=true from E13 to E10 "heeft"
R2. Association with isDirected=true from E20 to E19 "informering"
R3. Association with isDirected=true from E23 to E26 "betreft"
R4. Association with isDirected=true from E24 to E23 "basis van"
R5. Association with isDirected=true from E21 to E28 "bevat"
R6. Association with isDirected=true from E21 to E32 "bevat"
R7. Association with isDirected=true from E22 to E29 "Voorziening Bijstandspartij"
R8. Association with isDirected=true from E22 to E29 "heeft voorziening"
R9. Association with isDirected=true from E22 to E39 "heeft"
R10. Association with isDirected=true from E22 to E27 "valt binnen doelgroep"
R11. Association with isDirected=true from E22 to E40 "heeft financiele situatie"
R12. Association with isDirected=true from E22 to E42 "bezit"
R13. Specialization from E22 to E26
R14. Association with isDirected=true from E22 to E21 "heeft"
R15. Association with isDirected=true from E22 to E44 "heeft"
R16. Association with isDirected=true from E22 to E43 "heeft"
R17. Association with isDirected=true from E22 to E38 "heeft uitstroomreden"
R18. Association with isDirected=true from E22 to E17 "heeft relatie"
R19. Association with isDirected=true from E22 to E33 "heeft participatietraject"
R20. Association with isDirected=true from E22 to E34 "heeft fraudegegevens"
R21. Association with isDirected=true from E22 to E29 "is partner van"
R22. Association with isDirected=true from E22 to E31 "levert tegenprestatie"
R23. Association with isDirected=true from E22 to E41 "heeft traject"
R24. Association with isDirected=true from E22 to E16 "maakt onderdeel uit van"
R25. Association with isDirected=true from E22 to E36 "heeft regeling"
R26. Specialization from E14 to E6
R27. Association with isDirected=true from E14 to E5 "leverde prestatie"
R28. Association with isDirected=true from E14 to E9 "heeft"
R29. Association with isDirected=true from E18 to E39 "heeft"
R30. Association with isDirected=true from E18 to E35 "geeft af"
R31. Specialization from E18 to E45
R32. Association with isDirected=true from E18 to E22 "ondersteunt client"
R33. Association with isDirected=true from E18 to E29
R34. Association with isDirected=true from E18 to E33 "begeleidt"
R35. Association with isDirected=true from E18 to E37 "maakt onderdeel uit van"
R36. Association with isDirected=true from E17 to E16 "maakt onderdeel van"
R37. Specialization from E17 to E10
R38. Association with isDirected=true from E16 to E15 "heeft als adres"
R39. Association with isDirected=true from E10 to E12 "maakt deel uit van"
R40. Association with isDirected=true from E10 to E16 "maakt onderdeel uit van"
R41. Association with isDirected=true from E30 to E20 "berust op"
R42. Association with isDirected=true from E26 to E23 "gezaghebbende"
R43. Association with isDirected=true from E25 to E23 "gezaghebbende"
R44. Association with isDirected=true from E5 to E22 "prestatie voor"
R45. Association with isDirected=true from E3 to E14 "heeft"
R46. Association with isDirected=true from E8 to E22 "betreft"
R47. Association with isDirected=true from E8 to E14 "leverancier"
R48. Association with isDirected=true from E4 to E22 "heeft"
R49. Association with isDirected=true from E4 to E14 "Verplichting aan"
R50. Association from E2 to E22 "betreft"
R51. Association with isDirected=true from E2 to E14 "Ingediend door"
R52. Association with isDirected=true from E1 to E22 "betreft"
R53. Association with isDirected=true from E1 to E14 "levert voorziening"
R54. Association with isDirected=true from E39 to E17 "heeft betrokkenen"
R55. Association with isDirected=true from E35 to E22
R56. Association with isDirected=true from E35 to E22 "betreft"
R57. Association with isDirected=true from E44 to E18
R58. Association with isDirected=true from E41 to E22 "heeft traject"
R59. Association with isDirected=true from E7 to E22 "heeft"
