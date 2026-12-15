Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 18 relationships.
Title: Local Byer

Elements:
E1. Grouping "Use Case"
E2. Stakeholder "Local Customer" (inside E1)
E3. Product "Purchasing Product" (inside E1)
E4. ApplicationProcess "Price evaluation" (inside E1)
E5. BusinessActor "Local Byer" (inside E1)
E6. Representation "Original product label at local language" (inside E1)
E7. ApplicationFunction "Capture Image" (inside E4)
E8. ApplicationInterface "ISeePricey.APP" (inside E1)
E9. ApplicationFunction "Recognize Image" (inside E4)
E10. ApplicationService "Price evaluation" (inside E1)
E11. Representation "Product digital twin" (inside E1)
E12. ApplicationFunction "Formalize Content" (inside E4)
E13. ApplicationInterface "ISeePricey GATE App" (inside E1)
E14. Value "Price mark" (inside E1)
E15. ApplicationFunction "Analyze Content" (inside E4)
E16. ApplicationInterface "ISeePricey Camunda Core" (inside E1)
E17. Representation "Price markup" (inside E1)
E18. ApplicationFunction "Mark product label" (inside E4)

Relationships:
R1. Association from E2 to E3 "Wants to purchase"
R2. Association from E6 to E3
R3. Specialization from E6 to E11
R4. Assignment from E5 to E2
R5. Serving from E8 to E5
R6. Triggering from E8 to E10
R7. Realization from E4 to E10
R8. Access with accessType=Write from E7 to E6
R9. Triggering from E7 to E9
R10. Triggering from E9 to E12
R11. Access with accessType=Write from E12 to E11
R12. Triggering from E12 to E15
R13. Triggering from E15 to E18
R14. Access with accessType=Write from E18 to E17
R15. Specialization from E17 to E11
R16. Serving from E16 to E15
R17. Association from E14 to R14
R18. Serving from E13 to E12
