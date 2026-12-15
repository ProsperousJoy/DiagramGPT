Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 15 relationships.
Title: Data Provision - Functional View

Elements:
E1. BusinessProcess "Find and Retrieve Requested Evidence" (inside E16)
E2. BusinessProcess "Provide Evidence to DC" (inside E16)
E3. BusinessInteraction "Provide Data to DC"
E4. BusinessInteraction "Consent Data Provision to DC" (inside E3)
E5. BusinessProcess "Gather Data" (inside E3)
E6. BusinessProcess "Deliver Data to DC" (inside E3)
E7. BusinessProcess "Authorize DC to Access Data" (inside E3)
E8. BusinessFunction "Provisioning Authorization Management"
E9. BusinessFunction "Data Protection"
E10. BusinessFunction "Evidence Management"
E11. BusinessFunction "Cross-Border Evidence Provision"
E12. BusinessFunction "Evidence Extraction" (inside E10)
E13. BusinessFunction "Evidence Transmission" (inside E11)
E14. BusinessFunction "Cross-Border Evidence Exchange"
E15. BusinessRole "Data Subject"
E16. BusinessRole "Data Provider"
E17. BusinessActor "MS-B Administration"

Relationships:
R1. Flow from E7 to E4
R2. Flow from E4 to E5
R3. Flow from E5 to E6
R4. Serving from E9 to E4
R5. Assignment from E16 to E11
R6. Assignment from E16 to E8
R7. Assignment from E16 to E10
R8. Assignment from E15 to E9
R9. Serving from E8 to E7
R10. Serving from E8 to E4
R11. Serving from E11 to E6
R12. Serving from E12 to E5
R13. Serving from E14 to E6
R14. Assignment from E17 to E16
R15. Flow from E1 to E2
