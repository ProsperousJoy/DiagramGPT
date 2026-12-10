Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 4 relationships.
Title: ba-mgt-dp-overview

Elements:
E1. BusinessProcess "Manage Evidence Provisioning Service"
E2. BusinessProcess "Identify Evidence Provisioning Capability" (inside E1)
E3. BusinessProcess "Publish Service Offering" (inside E1)
E4. BusinessRole "Data Provider"
E5. BusinessFunction "Service Offering Publication" (inside E4)
E6. BusinessInteraction "Service Offering Exchange"

Relationships:
R1. Assignment from E4 to E1
R2. Composition from E5 to E6
R3. Serving from E5 to E3
R4. Flow from E2 to E3
