Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 14 relationships.
Title: Business Process Diagram (Baseline)

Elements:
E1. BusinessActor "Customer"
E2. BusinessService "Policy Issuance Service"
E3. BusinessService "Claim Submission Service"
E4. BusinessProcess "Issue New Policy"
E5. BusinessProcess "Underwrite Risk" (inside E4)
E6. BusinessProcess "Produce Policy" (inside E4)
E7. BusinessProcess "Accept Policy" (inside E4)
E8. BusinessEvent "Request For Insurance Received"
E9. BusinessEvent "Claim Rejected"
E10. BusinessProcess "Handle Claim"
E11. BusinessProcess "Capture Information" (inside E10)
E12. BusinessProcess "Notify Additional Stakeholders" (inside E10)
E13. BusinessProcess "Validate" (inside E10)
E14. BusinessProcess "Investigate" (inside E10)
E15. BusinessProcess "Pay" (inside E10)
E16. BusinessEvent "Claim Received"
E17. OrJunction "OR junction" (inside E10)

Relationships:
R1. Realization from E10 to E3
R2. Triggering from E11 to E12
R3. Triggering from E12 to E13
R4. Triggering from E13 to E14
R5. Triggering from E14 to E17
R6. Triggering from E17 to E15
R7. Triggering from E17 to E9
R8. Realization from E4 to E2
R9. Triggering from E5 to E6
R10. Triggering from E6 to E7
R11. Triggering from E8 to E5
R12. Triggering from E16 to E11
R13. Serving from E2 to E1
R14. Serving from E3 to E1
