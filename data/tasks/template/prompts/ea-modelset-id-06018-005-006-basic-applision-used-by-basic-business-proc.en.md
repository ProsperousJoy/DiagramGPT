Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 14 relationships.
Title: 005+006 Basic Applision used by Basic Business Process

Elements:
E1. BusinessService "Business Service"
E2. BusinessInterface "Business Interface"
E3. BusinessObject "Business Object"
E4. BusinessProcess "Business Process"
E5. BusinessRole "Business Role"
E6. BusinessActor "Business Actor"
E7. ApplicationService "(Application Service)"
E8. ApplicationInterface "(Application Interface)"
E9. DataObject "(Data Object)"
E10. ApplicationFunction "(Application Function)"
E11. ApplicationComponent "(Application Component)"

Relationships:
R1. Assignment from E2 to E1
R2. Realization from E4 to E1
R3. Access with accessType=Write from E4 to E3
R4. Assignment from E5 to E4 "perform"
R5. Composition from E5 to E2
R6. Assignment from E6 to E5
R7. Composition from E11 to E8 "Compose"
R8. Assignment from E11 to E10 "perform"
R9. Access with accessType=Write from E10 to E9 "Access"
R10. Realization from E10 to E7 "Realize"
R11. Assignment from E8 to E7 "perform"
R12. Serving from E8 to E5
R13. Serving from E7 to E4
R14. Realization from E9 to E3 "Realize"
