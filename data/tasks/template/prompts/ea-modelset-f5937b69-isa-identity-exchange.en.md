Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 12 relationships.
Title: isa-identity-exchange

Elements:
E1. BusinessRole "Data Consumer"
E2. BusinessFunction "User Management"
E3. BusinessInteraction "Identity Exchange"
E4. BusinessFunction "User Identification" (inside E2)
E5. BusinessService "User Authentication Service"
E6. BusinessRole "Identity Provider"
E7. ApplicationComponent "TOOP User Management"
E8. ApplicationComponent "eIDAS eID"
E9. ApplicationFunction "User Identification" (inside E7)
E10. ApplicationService "Legal Entity Authentication"
E11. ApplicationFunction "Authentication Provision" (inside E8)
E12. ApplicationFunction "Attribute Provision" (inside E8)
E13. ApplicationComponent "eIDAS Node" (inside E8)
E14. ApplicationInterface "Legal Entity Authentication Interface"

Relationships:
R1. Assignment from E1 to E2
R2. Assignment from E6 to E5
R3. Composition from E4 to E3
R4. Serving from E5 to E3
R5. Realization from E10 to E5
R6. Serving from E10 to E9
R7. Realization from E11 to E10
R8. Assignment from E13 to E11
R9. Composition from E13 to E14
R10. Assignment from E13 to E12
R11. Assignment from E14 to E10
R12. Serving from E9 to E4
