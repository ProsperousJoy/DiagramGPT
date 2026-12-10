Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 12 relationships.
Title: ApplicationLayer

Elements:
E1. ApplicationService "Ordering service"
E2. ApplicationService "Menu Offering Service"
E3. ApplicationService "Filtering Service"
E4. ApplicationInterface "WebApp"
E5. ApplicationInterface "HTTP REST API's"
E6. ApplicationInterface "CRM HTTP REST APIs"
E7. ApplicationInterface "National Health System API"
E8. ApplicationComponent "CRM System"
E9. ApplicationComponent "Order manager"
E10. ApplicationFunction "Order Management" (inside E9)
E11. ApplicationFunction "Menu Evaluator" (inside E9)
E12. ApplicationFunction "Customer Management" (inside E8)
E13. ApplicationFunction "Inventory Management" (inside E8)
E14. DataObject "Order"

Relationships:
R1. Composition from E9 to E5
R2. Composition from E9 to E4
R3. Realization from E9 to E1
R4. Realization from E9 to E2
R5. Realization from E9 to E3
R6. Access with accessType=ReadWrite from E10 to E14
R7. Composition from E8 to E6
R8. Assignment from E5 to E3
R9. Serving from E7 to E8
R10. Assignment from E4 to E1
R11. Assignment from E4 to E2
R12. Serving from E6 to E11
