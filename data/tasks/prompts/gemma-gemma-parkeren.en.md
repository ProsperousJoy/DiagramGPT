Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 16 relationships.
Title: Parkeren

Elements:
E1. BusinessObject "Object"
E2. BusinessObject "Medewerker"
E3. Grouping "Parkeren"
E4. BusinessObject "Parkeergarage" (inside E3)
E5. BusinessObject "Naheffing" (inside E3)
E6. BusinessObject "Parkeerscan" (inside E3)
E7. BusinessObject "Voertuig" (inside E3)
E8. BusinessObject "Parkeervlak" (inside E3)
E9. BusinessObject "Belprovider" (inside E3)
E10. BusinessObject "Parkeerrecht" (inside E3)
E11. BusinessObject "Parkeervergunning" (inside E3)
E12. BusinessObject "Parkeerzone" (inside E3)
E13. BusinessObject "Rechtspersoon"
E14. BusinessObject "Ingezetene"
E15. BusinessObject "Leverancier"

Relationships:
R1. Specialization from E4 to E12
R2. Association with isDirected=true from E12 to E8 "bevat"
R3. Association with isDirected=true from E6 to E10 "verificatie"
R4. Association with isDirected=true from E6 to E8 "betreft"
R5. Association with isDirected=true from E6 to E5 "komt voort uit"
R6. Association with isDirected=true from E6 to E2 "uitgevoerd door"
R7. Association with isDirected=true from E6 to E7 "betreft"
R8. Association with isDirected=true from E10 to E9 "leverancier"
R9. Association with isDirected=true from E10 to E7 "betreft"
R10. Association with isDirected=true from E10 to E12 "betreft"
R11. Specialization from E9 to E15
R12. Association with isDirected=true from E11 to E14
R13. Association with isDirected=true from E11 to E12 "geldig voor"
R14. Association with isDirected=true from E11 to E13 "houder"
R15. Association with isDirected=true from E11 to E10 "resulteert"
R16. Association with isDirected=true from E1 to E7 "is"
