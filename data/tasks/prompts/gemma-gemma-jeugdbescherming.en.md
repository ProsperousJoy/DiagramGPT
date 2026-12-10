Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 9 relationships.
Title: Jeugdbescherming

Elements:
E1. BusinessObject "Incident"
E2. Grouping "Jeugdbescherming"
E3. BusinessObject "Zorgelijke Situatie" (inside E2)
E4. BusinessObject "Leefgebied" (inside E2)
E5. BusinessObject "Informering" (inside E2)
E6. BusinessObject "NatuurlijkPersoon"
E7. BusinessObject "AanvraagOfMelding"
E8. BusinessObject "Zorgmelding" (inside E2)
E9. BusinessObject "Medewerker"

Relationships:
R1. Association with isDirected=true from E8 to E9 "betrokken professional"
R2. Association with isDirected=true from E8 to E6 "betrokkenen"
R3. Association with isDirected=true from E8 to E6 "betreft"
R4. Specialization from E8 to E7
R5. Association with isDirected=true from E8 to E3 "naar aanleiding van"
R6. Association with isDirected=true from E3 to E1 "berust op"
R7. Association with isDirected=true from E3 to E4 "toelichting"
R8. Association with isDirected=true from E5 to E6 "informering"
R9. Association with isDirected=true from E1 to E5 "informering"
