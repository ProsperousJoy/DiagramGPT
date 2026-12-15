Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 5 relationships.
Title: bi-svc-offering-exchange

Elements:
E1. BusinessRole "Data Provider"
E2. BusinessObject "Service Offering"
E3. BusinessRole "Evidence Service Broker"
E4. BusinessFunction "Service Offering Publication" (inside E1)
E5. BusinessInteraction "Service Offering Exchange"
E6. BusinessFunction "Service Offering Management" (inside E3)
E7. BusinessService "Offering Management Service"

Relationships:
R1. Access with accessType=ReadWrite from E5 to E2
R2. Assignment from E3 to E7
R3. Realization from E6 to E7
R4. Composition from E4 to E5
R5. Serving from E7 to E5
