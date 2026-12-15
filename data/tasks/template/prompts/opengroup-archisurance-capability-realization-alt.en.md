Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 21 relationships.
Title: Capability Realization (alt.)

Elements:
E1. Capability "Marketing"
E2. Capability "Sales And Distribution"
E3. Capability "Customer Management"
E4. Capability "Policy and Claim Management"
E5. Capability "Product Management"
E6. Capability "Money Management"
E7. Capability "Asset Management"
E8. AndJunction "Junction (6)"
E9. AndJunction "Junction (3)"
E10. BusinessFunction "Marketing"
E11. BusinessFunction "Sales"
E12. BusinessFunction "Customer Relations"
E13. BusinessFunction "Claims Handling"
E14. BusinessFunction "Underwriting"
E15. BusinessFunction "Actuarial"
E16. BusinessFunction "Finance"
E17. BusinessFunction "Investment Management"
E18. BusinessActor "Front Office"
E19. BusinessActor "Back Office"
E20. BusinessActor "Marketing & Sales" (inside E18)
E21. BusinessActor "Customer Service" (inside E18)
E22. BusinessActor "Auto Back Office" (inside E19)
E23. BusinessActor "Homeowner's & Travel Back Office" (inside E19)
E24. BusinessActor "Legal Expense Back Office" (inside E19)

Relationships:
R1. Assignment from E20 to E11
R2. Assignment from E20 to E10
R3. Assignment from E21 to E12
R4. Assignment from E21 to E13
R5. Realization from E13 to E8
R6. Realization from E10 to E1
R7. Realization from E17 to E9
R8. Realization from E12 to E3
R9. Realization from E14 to E8
R10. Realization from E15 to E5
R11. Realization from E15 to E8
R12. Realization from E8 to E4
R13. Realization from E16 to E6
R14. Realization from E16 to E9
R15. Realization from E9 to E7
R16. Realization from E11 to E2
R17. Assignment from E19 to E17
R18. Assignment from E19 to E15
R19. Assignment from E19 to E13
R20. Assignment from E19 to E14
R21. Assignment from E19 to E16
