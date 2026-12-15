Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 6 relationships.
Title: Value Stream / Capability Cross-Mapping Blueprint

Elements:
E1. Label (no label)
E2. Label (no label)
E3. ValueStream "L1 Acquire Loan"
E4. ValueStream "L2 Receive Application" (inside E3)
E5. ValueStream "L2 Process Fee Payment" (inside E3)
E6. ValueStream "L2 Validate Application" (inside E3)
E7. ValueStream "L2 Approval Loan" (inside E3)
E8. ValueStream "L2 Issue Second Approval" (inside E3)
E9. ValueStream "L2 Issue Loan" (inside E3)
E10. Capability "L2 Agreement Structuring"
E11. Capability "Submission Maangement"
E12. Capability "Agreement/Payment Matching"
E13. Capability "L2 Cusotmer Information Management"
E14. Capability "L3 Agreement Definition"
E15. Capability "Work Queue Routing Management"
E16. Capability "Agreement File Management"
E17. Capability "Notification"

Relationships:
R1. Triggering from E7 to E8
R2. Triggering from E6 to E7
R3. Triggering from E5 to E6
R4. Triggering from E8 to E9
R5. Triggering from E4 to E5
R6. Composition from E10 to E14
