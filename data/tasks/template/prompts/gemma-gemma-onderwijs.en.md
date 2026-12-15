Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 24 relationships.
Title: Onderwijs

Elements:
E1. BusinessObject "Ziekmelding Leerlingenvervoer"
E2. BusinessObject "Doorgeleiding OM"
E3. BusinessObject "Verzuimmelding"
E4. BusinessObject "NietNatuurlijkPersoon"
E5. BusinessObject "Vrijstelling"
E6. BusinessObject "Procesverbaal Onderwijs"
E7. BusinessObject "Sportlocatie"
E8. Grouping "Onderwijs"
E9. BusinessObject "Leerjaar" (inside E8)
E10. BusinessObject "Klacht Leerlingenvervoer"
E11. BusinessObject "Ouder Of Verzorger" (inside E8)
E12. BusinessObject "IngeschrevenPersoon"
E13. BusinessObject "School" (inside E8)
E14. BusinessObject "Uitschrijving" (inside E8)
E15. BusinessObject "Leerling" (inside E8)
E16. BusinessObject "Onderwijsloopbaan" (inside E8)
E17. BusinessObject "Startkwalificatie" (inside E8)
E18. BusinessObject "Beslissing"
E19. BusinessObject "Loopbaanstap" (inside E8)
E20. BusinessObject "Inschrijving" (inside E8)
E21. BusinessObject "Onderwijsniveau" (inside E8)
E22. BusinessObject "AanvraagOfMelding"

Relationships:
R1. Association with isDirected=true from E20 to E13 "heeft"
R2. Specialization from E13 to E4
R3. Association with isDirected=true from E13 to E16 "kent"
R4. Association with isDirected=true from E13 to E7 "gebruikt"
R5. Association with isDirected=true from E13 to E14 "heeft"
R6. Association with isDirected=true from E15 to E17 "heeft"
R7. Association with isDirected=true from E15 to E6 "betreft leerling"
R8. Association with isDirected=true from E15 to E5 "heeft"
R9. Association with isDirected=true from E15 to E3 "heeft"
R10. Specialization from E15 to E12
R11. Association with isDirected=true from E15 to E1 "betreft"
R12. Association with isDirected=true from E15 to E16 "heeft"
R13. Association with isDirected=true from E15 to E14 "heeft"
R14. Association with isDirected=true from E15 to E20 "heeft"
R15. Specialization from E11 to E12
R16. Association with isDirected=true from E2 to E11 "verantwoordelijk ouder"
R17. Association with isDirected=true from E6 to E11 "verantwoordelijke ouder"
R18. Association with isDirected=true from E22 to E15 "betreft"
R19. Association with isDirected=true from E22 to E13 "betreft"
R20. Association with isDirected=true from E18 to E15 "betreft"
R21. Association with isDirected=true from E18 to E13 "betreft"
R22. Association with isDirected=true from E5 to E13 "heeft"
R23. Association with isDirected=true from E3 to E13 "heeft"
R24. Association with isDirected=true from E10 to E15 "betreft"
