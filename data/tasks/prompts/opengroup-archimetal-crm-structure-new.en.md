Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 5 relationships.
Title: CRM structure_new

Elements:
E1. ApplicationComponent "CRM system"
E2. BusinessObject "Customer data"
E3. ApplicationComponent "Analytics and reporting" (inside E1)
E4. ApplicationComponent "Customer data component" (inside E1)
E5. BusinessObject "Customer credit profile"
E6. BusinessObject "Contract data"
E7. ApplicationComponent "Order management component" (inside E1)
E8. ApplicationComponent "Contracts component" (inside E1)
E9. ApplicationComponent "Customer order notifications component" (inside E1)
E10. BusinessObject "Order data"

Relationships:
R1. Access with accessType=Write from E4 to E2
R2. Access with accessType=Write from E7 to E10
R3. Access with accessType=Write from E8 to E6
R4. Access with accessType=Read from E9 to E10
R5. Composition from E2 to E5
