Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 5 relationships.
Title: CRM structure_new

Elements:
E1. ApplicationComponent "CRM system"
E2. ApplicationComponent "Analytics and reporting" (inside E1)
E3. ApplicationComponent "Customer data component" (inside E1)
E4. BusinessObject "Customer data"
E5. BusinessObject "Customer credit profile"
E6. ApplicationComponent "Order management component" (inside E1)
E7. ApplicationComponent "Contracts component" (inside E1)
E8. BusinessObject "Contract data"
E9. ApplicationComponent "Customer order notifications component" (inside E1)
E10. BusinessObject "Order data"

Relationships:
R1. Access with accessType=Write from E3 to E4
R2. Access with accessType=Write from E7 to E8
R3. Access with accessType=Write from E6 to E10
R4. Access with accessType=Read from E9 to E10
R5. Composition from E4 to E5
