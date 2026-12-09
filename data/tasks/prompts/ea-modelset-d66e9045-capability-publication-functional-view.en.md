Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 6 relationships.
Title: Capability Publication - Functional View

Elements:
E1. BusinessProcess "Publish DP Capability"
E2. BusinessInteraction "Publish Supported Data" (inside E1)
E3. BusinessInteraction "Transform Data" (inside E1)
E4. BusinessProcess "Register DP Capability" (inside E1)
E5. BusinessFunction "Provisioning Capability Management"
E6. BusinessFunction "Evidence Semantics Management"
E7. BusinessFunction "Data Provider Management"
E8. BusinessFunction "Provisioning Capability Publication" (inside E5)
E9. BusinessFunction "Evidence Semantics Mapping" (inside E6)
E10. BusinessFunction "DP Capability Registration" (inside E7)
E11. BusinessRole "Data Provider"

Relationships:
R1. Flow from E2 to E3
R2. Flow from E3 to E4
R3. Assignment from E11 to E5
R4. Serving from E10 to E4
R5. Serving from E9 to E3
R6. Serving from E8 to E2
