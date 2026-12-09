Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 40 relationships.
Title: Generiek Jeugd en Wmo

Elements:
E1. BusinessObject "Leverancier"
E2. Grouping "Generiek Jeugd en Wmo"
E3. BusinessObject "Levering" (inside E2)
E4. BusinessObject "PGB-Toekenning" (inside E2)
E5. BusinessObject "Melding Eigen bijdrage" (inside E2)
E6. BusinessObject "Beperking" (inside E2)
E7. BusinessObject "Declaratie" (inside E2)
E8. BusinessObject "Toewijzing" (inside E2)
E9. BusinessObject "Score" (inside E2)
E10. BusinessObject "Leefgebied" (inside E2)
E11. BusinessObject "Beschikte Voorziening" (inside E2)
E12. BusinessObject "Voorziening" (inside E2)
E13. BusinessObject "Zelfredzaamheidmatrix" (inside E2)
E14. BusinessObject "Beschikking" (inside E2)
E15. BusinessObject "Contract"
E16. BusinessObject "Tarief" (inside E2)
E17. BusinessObject "Verzoek om Toewijzing" (inside E2)
E18. BusinessObject "Inkooporder"
E19. BusinessObject "AOM_AanvraagWmoJeugd" (inside E2)
E20. BusinessObject "Verplichting WMO Jeugd" (inside E2)
E21. BusinessObject "Team" (inside E2)
E22. BusinessObject "AanvraagOfMelding"
E23. BusinessObject "Clientbegeleider"
E24. BusinessObject "Client"

Relationships:
R1. Association with isDirected=true from E16 to E1 "heeft"
R2. Association with isDirected=true from E12 to E16 "heeft"
R3. Association with isDirected=true from E17 to E12 "betreft"
R4. Association with isDirected=true from E17 to E14 "leidt tot"
R5. Association with isDirected=true from E17 to E24 "betreft"
R6. Association with isDirected=true from E17 to E1 "leverancier"
R7. Association with isDirected=true from E14 to E24
R8. Association with isDirected=true from E14 to E11 "heeft voorzieningen"
R9. Association with isDirected=true from E14 to E24 "betreft"
R10. Association with isDirected=true from E14 to E8 "toewijzing"
R11. Association with isDirected=true from E9 to E10 "score bij leeggebied"
R12. Association with isDirected=true from E11 to E12 "is voorziening"
R13. Association with isDirected=true from E11 to E8 "Toegewezen Product"
R14. Association from E8 to E7 "is op basis van"
R15. Association with isDirected=true from E8 to E24 "betreft"
R16. Association with isDirected=true from E8 to E1 "levert voorziening"
R17. Association with isDirected=true from E19 to E24 "heeft"
R18. Association with isDirected=true from E19 to E14 "leidt_tot"
R19. Specialization from E19 to E22
R20. Association with isDirected=true from E5 to E14 "betreft"
R21. Association with isDirected=true from E6 to E14 "is gebaseerd op"
R22. Association with isDirected=true from E3 to E8 "geleverde zorg"
R23. Association with isDirected=true from E3 to E14 "geleverde prestatie"
R24. Association with isDirected=true from E3 to E24 "prestatie voor"
R25. Association with isDirected=true from E3 to E12 "voorziening"
R26. Association from E7 to E14 "is voor"
R27. Association from E7 to E24 "betreft"
R28. Association with isDirected=true from E7 to E1 "Ingediend door"
R29. Association with isDirected=true from E20 to E1 "Verplichting aan"
R30. Association with isDirected=true from E20 to E19
R31. Specialization from E20 to E18
R32. Association with isDirected=true from E20 to E24 "heeft"
R33. Association with isDirected=true from E20 to E11
R34. Association with isDirected=true from E13 to E10 "onderkent leefgebiieden"
R35. Association with isDirected=true from E4 to E11 "betreft"
R36. Association with isDirected=true from E1 to E3 "leverde prestatie"
R37. Association with isDirected=true from E15 to E16 "bevat"
R38. Association with isDirected=true from E24 to E9 "heeft"
R39. Association with isDirected=true from E23 to E21 "maakt onderdeel uit van"
R40. Association with isDirected=true from E23 to E14 "geeft af"
