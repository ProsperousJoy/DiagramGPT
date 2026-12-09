Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 13 relationships.
Title: Evidence Retrieval

Elements:
E1. BusinessRole "Deputy Data Subject"
E2. BusinessRole "Data Consumer"
E3. BusinessActor "MS-A Administation"
E4. BusinessFunction "Procedure Authorization Management" (inside E2)
E5. BusinessFunction "Procedure and Evidence Management" (inside E2)
E6. BusinessFunction "Cross-Border Evidence Processing" (inside E2)
E7. BusinessRole "Identity Provider"
E8. BusinessCollaboration "Business Collaboration"
E9. BusinessActor "MS-B IdP Organisation"
E10. BusinessFunction "Identification and Authentication" (inside E7)
E11. BusinessFunction "Cross-Border Evidence Exchange" (inside E8)
E12. BusinessFunction "Evidence Semantics Management" (inside E8)
E13. BusinessFunction "Data Provider Management" (inside E8)
E14. BusinessRole "Data Provider"
E15. BusinessFunction "Provisioning Capability Management" (inside E14)
E16. BusinessFunction "Provisioning Authorization Management" (inside E14)
E17. BusinessFunction "Evidence Management" (inside E14)
E18. BusinessFunction "Cross-Border Evidence Provision" (inside E14)
E19. BusinessActor "MS-B Administration"

Relationships:
R1. Flow from E2 to E7 "Auth Request"
R2. Flow from E2 to E8 "Evidence Request"
R3. Flow from E1 to E2
R4. Flow from E7 to E2 "Authentication"
R5. Flow from E14 to E8 "Evidence"
R6. Flow from E14 to E8 "Capability Publication"
R7. Assignment from E9 to E7
R8. Assignment from E3 to E2
R9. Assignment from E19 to E14
R10. Composition from E8 to E2
R11. Composition from E8 to E14
R12. Flow from E8 to E2 "Evidence"
R13. Flow from E8 to E14 "Evidence Request"
