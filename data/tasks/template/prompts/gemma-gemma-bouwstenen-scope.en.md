Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 8 relationships.
Title: Bouwstenen-scope

Elements:
E1. BusinessProcess "Bedrijfsproces"
E2. Container "Bouwsteen 1"
E3. Container "Bouwsteen 2"
E4. Container "Bouwsteen 3"
E5. BusinessService "Deelservice 1" (inside E2)
E6. BusinessService "Deelservice 2" (inside E3)
E7. BusinessService "Deelservice 3" (inside E4)
E8. BusinessProcess "Deelproces" (inside E2)
E9. BusinessObject "Bedrijfsobject" (inside E2)
E10. ApplicationService "Applicatie-service" (inside E2)
E11. DataObject "Gegevens-object" (inside E2)

Relationships:
R1. Serving from E10 to E8
R2. Access with accessType=Write from E10 to E11
R3. Realization from E11 to E9
R4. Access with accessType=Write from E8 to E9
R5. Realization from E8 to E5
R6. Serving from E5 to E1
R7. Serving from E6 to E1
R8. Serving from E7 to E1
