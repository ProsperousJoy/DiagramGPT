Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 21 relationships.
Title: Griffie

Elements:
E1. BusinessObject "Ingezetene"
E2. BusinessObject "Video-opname"
E3. Grouping "Griffie"
E4. BusinessObject "Raadscommissie" (inside E3)
E5. BusinessObject "Vergadering" (inside E3)
E6. BusinessObject "Agendapunt" (inside E3)
E7. BusinessObject "Raadsstuk" (inside E3)
E8. BusinessObject "Dossier" (inside E3)
E9. BusinessObject "Stemming" (inside E3)
E10. BusinessObject "Raadslid" (inside E3)
E11. BusinessObject "Collegelid" (inside E3)
E12. BusinessObject "Indiener" (inside E3)
E13. BusinessObject "Aanwezige Deelnemer" (inside E3)
E14. BusinessObject "Rechtspersoon"
E15. BusinessObject "NatuurlijkPersoon"

Relationships:
R1. Association with isDirected=true from E10 to E4 "is lid van"
R2. Specialization from E10 to E1
R3. Association with isDirected=true from E10 to E13 "is"
R4. Association with isDirected=true from E13 to E15 "is"
R5. Association with isDirected=true from E13 to E11 "is"
R6. Association with isDirected=true from E4 to E5 "heeft"
R7. Association with isDirected=true from E12 to E7 "heeft"
R8. Association with isDirected=true from E12 to E11 "is"
R9. Association with isDirected=true from E12 to E14 "is"
R10. Association with isDirected=true from E12 to E10 "is"
R11. Association with isDirected=true from E9 to E6 "hoort bij"
R12. Association with isDirected=true from E9 to E7 "betreft"
R13. Association with isDirected=true from E7 to E5 "wordt behandeld in"
R14. Association with isDirected=true from E7 to E6 "behandelt"
R15. Association with isDirected=true from E8 to E7 "hoort bij"
R16. Association with isDirected=true from E5 to E13
R17. Association with isDirected=true from E5 to E6 "heeft"
R18. Association with isDirected=true from E5 to E7 "heeft verslag"
R19. Association with isDirected=true from E5 to E2 "betreft"
R20. Specialization from E11 to E1
R21. Association with isDirected=true from E2 to E6 "betreft"
