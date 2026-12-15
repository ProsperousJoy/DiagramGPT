Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 18 relationships.
Title: Afval

Elements:
E1. Grouping "Afval"
E2. BusinessObject "Vuilniswagen" (inside E1)
E3. BusinessObject "Rit" (inside E1)
E4. BusinessObject "Ophaalmoment" (inside E1)
E5. BusinessObject "Container" (inside E1)
E6. BusinessObject "Locatie" (inside E1)
E7. BusinessObject "Prijsafspraak" (inside E1)
E8. BusinessObject "Route" (inside E1)
E9. BusinessObject "Storting" (inside E1)
E10. BusinessObject "Fractie" (inside E1)
E11. BusinessObject "Pas" (inside E1)
E12. BusinessObject "Milieustraat" (inside E1)
E13. BusinessObject "Melding" (inside E1)
E14. BusinessObject "AanvraagOfMelding"

Relationships:
R1. Specialization from E13 to E14
R2. Association with isDirected=true from E13 to E10 "betreft"
R3. Association with isDirected=true from E13 to E6 "betreft"
R4. Association with isDirected=true from E8 to E10 "ophalen"
R5. Association with isDirected=true from E8 to E6 "gaat langs"
R6. Association with isDirected=true from E3 to E2 "uitgevoerd met"
R7. Association with isDirected=true from E3 to E4 "heeft"
R8. Association with isDirected=true from E3 to E8 "volgens"
R9. Association with isDirected=true from E7 to E10 "betreft"
R10. Association with isDirected=true from E4 to E5 "gelost"
R11. Association with isDirected=true from E4 to E6 "gestopt op"
R12. Association with isDirected=true from E11 to E9 "uitgevoerde storting"
R13. Association with isDirected=true from E11 to E12 "geldig voor"
R14. Association with isDirected=true from E12 to E10 "inzamelpunt van"
R15. Association with isDirected=true from E9 to E10 "fractie"
R16. Association with isDirected=true from E9 to E12 "bij"
R17. Association with isDirected=true from E5 to E6 "heeft"
R18. Association with isDirected=true from E5 to E10 "geschikt voor"
