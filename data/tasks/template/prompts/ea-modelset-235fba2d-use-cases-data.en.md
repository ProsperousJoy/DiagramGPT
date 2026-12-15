Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 11 relationships.
Title: Use Cases: data

Elements:
E1. BusinessRole "Field Find"
E2. BusinessFunction "Find Data"
E3. BusinessRole "Entity Find"
E4. BusinessFunction "Insert Data"
E5. BusinessRole "Entity Insert"
E6. BusinessActor "Authenticated User"
E7. BusinessFunction "Delete Data"
E8. BusinessRole "Entity Delete"
E9. BusinessFunction "Save Data"
E10. BusinessRole "Entity Update"
E11. BusinessFunction "Update Data"
E12. BusinessRole "Entity Update"

Relationships:
R1. Serving from E2 to E3
R2. Serving from E4 to E5
R3. Serving from E9 to E10
R4. Serving from E11 to E10
R5. Serving from E7 to E8
R6. Assignment from E6 to E3
R7. Assignment from E6 to E5
R8. Assignment from E6 to E10
R9. Assignment from E6 to E8
R10. Specialization from E1 to E3
R11. Specialization from E12 to E10
