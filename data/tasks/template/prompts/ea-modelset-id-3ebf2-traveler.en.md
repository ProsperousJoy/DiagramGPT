Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 24 relationships.
Title: Traveler

Elements:
E1. Grouping "UseCase"
E2. Product "Purchasing Product" (inside E1)
E3. Stakeholder "Traveler" (inside E1)
E4. ApplicationProcess "Translate and Convert Image" (inside E1)
E5. BusinessActor "Traveler" (inside E1)
E6. Representation "Original product label at local language" (inside E1)
E7. ApplicationFunction "Capture Image" (inside E4)
E8. ApplicationInterface "ISeePricey.APP" (inside E1)
E9. ApplicationService "Product Label Translate and Convert" (inside E1)
E10. ApplicationFunction "Recognize Image" (inside E4)
E11. TechnologyService "Google OCR API" (inside E1)
E12. DataObject "Product Semantic Core" (inside E1)
E13. ApplicationFunction "Formalize Content" (inside E4)
E14. ApplicationInterface "ISeePricey GATE App" (inside E1)
E15. Representation "Product digital twin" (inside E1)
E16. ApplicationFunction "Translate Content" (inside E4)
E17. ApplicationFunction "Convert prices" (inside E4)
E18. DataObject "Formal Product Description" (inside E1)
E19. Value "Price conversion, Product label translation" (inside E1)
E20. AndJunction "Junction" (inside E4)
E21. Representation "Product label representation" (inside E1)
E22. ApplicationFunction "Prepare results representation" (inside E4)

Relationships:
R1. Association from E3 to E2 "Wants to purchase"
R2. Association from E6 to E2
R3. Specialization from E6 to E15
R4. Serving from E8 to E5
R5. Triggering from E8 to E9
R6. Assignment from E5 to E3
R7. Realization from E4 to E9
R8. Access with accessType=Write from E7 to E6
R9. Triggering from E7 to E10
R10. Triggering from E10 to E13
R11. Access with accessType=Write from E13 to E12
R12. Access with accessType=Write from E13 to E15
R13. Triggering from E13 to E16
R14. Triggering from E13 to E17
R15. Triggering from E16 to E20
R16. Triggering from E17 to E20
R17. Access with accessType=Write from E22 to E21 "Converted and translated"
R18. Triggering from E20 to E22
R19. Aggregation from E18 to E12
R20. Association from E18 to E15
R21. Serving from E11 to E10
R22. Specialization from E21 to E15
R23. Association from E19 to R17
R24. Serving from E14 to E13
