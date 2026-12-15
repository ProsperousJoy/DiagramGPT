Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 22 relationships.
Title: Functional Decomposition Diagram (Baseline)

Elements:
E1. BusinessActor "Customer"
E2. BusinessActor "Front Office"
E3. BusinessActor "Back Office"
E4. BusinessFunction "Claims Submission" (inside E1)
E5. BusinessFunction "Customer Relations" (inside E2)
E6. BusinessFunction "Claims" (inside E3)
E7. BusinessFunction "Buying Insurance" (inside E1)
E8. BusinessFunction "Sales" (inside E2)
E9. BusinessFunction "Finance" (inside E3)
E10. BusinessFunction "Underwriting" (inside E3)
E11. BusinessFunction "Information Provisioning" (inside E1)
E12. BusinessFunction "Marketing" (inside E2)
E13. BusinessFunction "Investment Management" (inside E3)
E14. BusinessFunction "Actuarial" (inside E3)
E15. BusinessActor "Shared Service Center"
E16. BusinessActor "Bank"
E17. BusinessFunction "Document Processing" (inside E15)
E18. BusinessFunction "Banking" (inside E16)

Relationships:
R1. Flow from E3 to E17 "documents"
R2. Flow from E13 to E9 "money"
R3. Flow from E13 to E18 "money"
R4. Flow from E9 to E13 "money"
R5. Flow from E9 to E6 "premium payment status"
R6. Flow from E10 to E9 "financial obligations"
R7. Flow from E10 to E6 "policies"
R8. Flow from E6 to E9 "claim payments due"
R9. Flow from E14 to E9 "financial risk"
R10. Flow from E14 to E10 "premium info"
R11. Flow from E14 to E12 "premium info"
R12. Flow from E4 to E5 "claims"
R13. Flow from E7 to E8 "requests"
R14. Flow from E11 to E5 "customer info"
R15. Flow from E18 to E13 "money"
R16. Flow from E17 to E3 "documents"
R17. Flow from E5 to E8 "customer info"
R18. Flow from E5 to E6 "claims"
R19. Flow from E8 to E7 "policies"
R20. Flow from E8 to E9 "new contracts, premiums due"
R21. Flow from E12 to E8 "product info"
R22. Flow from E12 to E11 "product info"
