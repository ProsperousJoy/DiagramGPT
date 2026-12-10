Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 17 relationships.
Title: toop-business-model

Elements:
E1. BusinessActor "Administation"
E2. BusinessService "Public Service"
E3. BusinessInterface "Public Service Interface"
E4. BusinessRole "Business Role"
E5. BusinessInteraction "Business Interaction"
E6. BusinessFunction "Capability Level 1"
E7. BusinessFunction "Business Capability"
E8. BusinessObject "Business Object"
E9. ApplicationComponent "Component"
E10. ApplicationFunction "Functionality"
E11. DataObject "Data Object"
E12. ApplicationInterface "DSI Interface"
E13. ApplicationService "DSI Service"
E14. ApplicationFunction "DSI Feature"
E15. ApplicationComponent "DSI Component"
E16. DataObject "DSI Object"

Relationships:
R1. Assignment from E3 to E2
R2. Serving from E7 to E5
R3. Access with accessType=ReadWrite from E7 to E8
R4. Assignment from E4 to E6
R5. Serving from E10 to E7
R6. Access with accessType=ReadWrite from E10 to E11
R7. Assignment from E9 to E10
R8. Realization from E5 to E2
R9. Assignment from E1 to E4
R10. Realization from E11 to E8
R11. Composition from E15 to E12
R12. Realization from E15 to E13
R13. Access with accessType=Write from E15 to E16
R14. Assignment from E15 to E14
R15. Assignment from E12 to E13
R16. Composition from E6 to E7
R17. Serving from E14 to E10
