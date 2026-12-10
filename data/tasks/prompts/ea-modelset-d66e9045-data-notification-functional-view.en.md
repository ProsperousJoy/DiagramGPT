Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 11 relationships.
Title: Data Notification - Functional View

Elements:
E1. BusinessEvent "Data Changed at DP"
E2. BusinessEvent "Data Change Notified at DC"
E3. BusinessInteraction "Notify Data Change"
E4. BusinessProcess "Look up Subscribers" (inside E3)
E5. BusinessInteraction "Transform to DC Data" (inside E3)
E6. BusinessInteraction "Notify Subscribers" (inside E3)
E7. BusinessInteraction "Publish Data Change" (inside E3)
E8. BusinessFunction "Cross-Border Evidence Provision"
E9. BusinessFunction "Evidence Event Management"
E10. BusinessFunction "Evidence Semantics Management"
E11. BusinessFunction "Cross-Border Evidence Exchange"
E12. BusinessFunction "Evidence Notification" (inside E8)
E13. BusinessFunction "Notification Management" (inside E9)
E14. BusinessFunction "Subscription Management" (inside E9)
E15. BusinessFunction "Evidence Semantics Mapping" (inside E10)
E16. BusinessRole "Data Provider"

Relationships:
R1. Flow from E5 to E6
R2. Flow from E4 to E5
R3. Triggering from E6 to E2
R4. Flow from E7 to E4
R5. Serving from E11 to E6
R6. Assignment from E16 to E8
R7. Triggering from E1 to E7
R8. Serving from E13 to E7
R9. Serving from E14 to E4
R10. Serving from E15 to E5
R11. Serving from E12 to E7
