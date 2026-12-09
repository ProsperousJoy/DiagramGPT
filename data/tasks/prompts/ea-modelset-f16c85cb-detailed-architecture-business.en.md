Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 22 relationships.
Title: Detailed Architecture - Business

Elements:
E1. Product "Data Station"
E2. BusinessService "Metadata Service" (inside E1)
E3. Product "Station Directory"
E4. BusinessRole "Train Dispatcher"
E5. DataObject "Data Station Metadata" (inside E2)
E6. BusinessInterface "API" (inside E2)
E7. BusinessService "Data Storage Service"
E8. ApplicationComponent "Metadata Bank" (inside E7)
E9. DataObject "Data Storage Service Metadata" (inside E8)
E10. BusinessInterface "Data Storage Interface" (inside E1)
E11. BusinessService "Data Interaction Service" (inside E1)
E12. BusinessService "Train Validation Service" (inside E11)
E13. Product "Data Train"
E14. DataObject "Dataset Metadata" (inside E8)
E15. BusinessRole "Train Owner"
E16. BusinessInterface "Data Interaction Interface" (inside E1)
E17. Representation "Train Metadata" (inside E13)
E18. Representation "Train Process Metadata" (inside E13)
E19. BusinessInterface "Query Interface" (inside E11)
E20. BusinessService "Consent Service" (inside E12)
E21. BusinessProcess "Billing" (inside E1)
E22. BusinessInterface "Container Environment" (inside E11)
E23. ApplicationComponent "Data Bank" (inside E7)
E24. BusinessProcess "Train Process" (inside E13)
E25. Product "Data Gateway"
E26. BusinessActor "PHT Authority"
E27. BusinessRole "Data Authority"

Relationships:
R1. Access with accessType=Write from E6 to E5
R2. Association from E20 to E25
R3. Association from E21 to E11
R4. Association from E21 to E10
R5. Assignment from E16 to E11
R6. Assignment from E16 to E2
R7. Assignment from E10 to E11
R8. Serving from E10 to E7
R9. Assignment from E10 to E2
R10. Serving from E13 to E16
R11. Aggregation from E17 to E18
R12. Association from E18 to E24
R13. Serving from E3 to E16
R14. Association from E27 to E25
R15. Association from E15 to E13
R16. Association from E4 to E13 "dispatches"
R17. Association from E4 to E3
R18. Association from E26 to E13 "validates"
R19. Association from E26 to E25 "validates"
R20. Association from E26 to E1 "validates"
R21. Association from E26 to E3 "validates"
R22. Association from E14 to E23
