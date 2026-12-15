Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 14 relationships.
Title: Archeologie

Elements:
E1. Grouping "Archeologie"
E2. BusinessObject "Magazijnlocatie" (inside E1)
E3. BusinessObject "locatie" (inside E1)
E4. BusinessObject "Archeologiebesluit" (inside E1)
E5. BusinessObject "Magazijnplaatsing" (inside E1)
E6. BusinessObject "Project" (inside E1)
E7. BusinessObject "Put" (inside E1)
E8. BusinessObject "Vlak" (inside E1)
E9. BusinessObject "Spoor" (inside E1)
E10. BusinessObject "Vulling" (inside E1)
E11. BusinessObject "Vondst" (inside E1)
E12. BusinessObject "boring" (inside E1)
E13. BusinessObject "Artefact" (inside E1)
E14. BusinessObject "Vindplaats" (inside E1)
E15. BusinessObject "Kaart" (inside E1)

Relationships:
R1. Association with isDirected=true from E5 to E2 "staat op"
R2. Association with isDirected=true from E5 to E6 "hoort bij"
R3. Association with isDirected=true from E6 to E12 "heeft"
R4. Association with isDirected=true from E6 to E7 "heeft"
R5. Association with isDirected=true from E6 to E3 "wordt begrensd door"
R6. Association with isDirected=true from E6 to E4 "heeft"
R7. Association with isDirected=true from E13 to E5 "vindbaar op"
R8. Association with isDirected=true from E9 to E10 "heeft"
R9. Association with isDirected=true from E10 to E11 "heeft"
R10. Association with isDirected=true from E8 to E9 "heeft"
R11. Association with isDirected=true from E14 to E6 "hoort bij"
R12. Association with isDirected=true from E7 to E3 "heeft locatie"
R13. Association with isDirected=true from E7 to E8 "heeft"
R14. Association with isDirected=true from E11 to E13 "bevat"
