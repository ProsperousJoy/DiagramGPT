Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 27 relationships.
Title: Leerplicht en Leerlingenvervoer

Elements:
E1. BusinessObject "Medewerker"
E2. BusinessObject "Leverancier"
E3. Grouping "Leerplicht en Leerlingenvervoer"
E4. BusinessObject "Doorgeleiding OM" (inside E3)
E5. BusinessObject "Leerplichtambtenaar" (inside E3)
E6. BusinessObject "Ouder Of Verzorger"
E7. BusinessObject "HALT-verwijzing" (inside E3)
E8. BusinessObject "Procesverbaal Onderwijs" (inside E3)
E9. BusinessObject "Beslissing" (inside E3)
E10. BusinessObject "Vervoerder" (inside E3)
E11. BusinessObject "Beschikking Leerlingenvervoer" (inside E3)
E12. BusinessObject "Ziekmelding Leerlingenvervoer" (inside E3)
E13. BusinessObject "School"
E14. BusinessObject "AanvraagOfMelding"
E15. BusinessObject "AanvraagOfMelding" (inside E3)
E16. BusinessObject "Aanvraag Leerlingenvervoer" (inside E3)
E17. BusinessObject "Klacht Leerlingenvervoer" (inside E3)
E18. BusinessObject "Vrijstelling" (inside E3)
E19. BusinessObject "Verzuimmelding" (inside E3)
E20. BusinessObject "Leerling"

Relationships:
R1. Specialization from E5 to E1
R2. Association with isDirected=true from E5 to E8 "opgelegd door"
R3. Association with isDirected=true from E8 to E6 "verantwoordelijke ouder"
R4. Specialization from E8 to E9
R5. Association with isDirected=true from E9 to E20 "betreft"
R6. Association with isDirected=true from E9 to E13 "betreft"
R7. Association with isDirected=true from E9 to E5 "behandelaar"
R8. Association with isDirected=true from E4 to E6 "verantwoordelijk ouder"
R9. Specialization from E4 to E9
R10. Specialization from E10 to E2
R11. Association with isDirected=true from E17 to E20 "betreft"
R12. Association with isDirected=true from E17 to E10 "betreft"
R13. Specialization from E11 to E9
R14. Association with isDirected=true from E11 to E10 "vervoerder"
R15. Specialization from E15 to E14
R16. Association with isDirected=true from E15 to E9 "leidt tot"
R17. Association with isDirected=true from E15 to E20 "betreft"
R18. Association with isDirected=true from E15 to E13 "betreft"
R19. Specialization from E19 to E15
R20. Association with isDirected=true from E19 to E13 "heeft"
R21. Specialization from E7 to E9
R22. Specialization from E18 to E9
R23. Association with isDirected=true from E18 to E13 "heeft"
R24. Association with isDirected=true from E20 to E18 "heeft"
R25. Association with isDirected=true from E20 to E12 "betreft"
R26. Association with isDirected=true from E20 to E19 "heeft"
R27. Association with isDirected=true from E20 to E8 "betreft leerling"
