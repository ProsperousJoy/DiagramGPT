Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 8 relationships.
Title: Data Subscription - Functional View

Elements:
E1. BusinessEvent "Data Change Required at DC"
E2. BusinessEvent "Data Change Subscribed"
E3. BusinessInteraction "Subscribe to Data Change"
E4. BusinessInteraction "Request Subscription to Data" (inside E3)
E5. BusinessInteraction "Locate Data Provider" (inside E3)
E6. BusinessInteraction "Transform to DP Data" (inside E3)
E7. BusinessProcess "Register Data Subscription" (inside E3)
E8. BusinessFunction "Data Provider Management"
E9. BusinessFunction "Evidence Semantics Management"
E10. BusinessFunction "Evidence Event Management"
E11. BusinessFunction "Data Provider Discovery" (inside E8)
E12. BusinessFunction "Evidence Semantics Mapping" (inside E9)
E13. BusinessFunction "Subscription Management" (inside E10)
E14. BusinessRole "Data Consumer"

Relationships:
R1. Serving from E13 to E7
R2. Flow from E5 to E6
R3. Flow from E6 to E7
R4. Triggering from E7 to E2
R5. Flow from E4 to E5
R6. Serving from E11 to E5
R7. Triggering from E1 to E4
R8. Serving from E12 to E6
