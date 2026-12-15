Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 21 hubungan.
Judul: Capability Realization (alt.)

Elemen:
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
E20. BusinessActor "Marketing & Sales" (di dalam E18)
E21. BusinessActor "Customer Service" (di dalam E18)
E22. BusinessActor "Auto Back Office" (di dalam E19)
E23. BusinessActor "Homeowner's & Travel Back Office" (di dalam E19)
E24. BusinessActor "Legal Expense Back Office" (di dalam E19)

Hubungan:
R1. Assignment dari E20 ke E11
R2. Assignment dari E20 ke E10
R3. Assignment dari E21 ke E12
R4. Assignment dari E21 ke E13
R5. Realization dari E13 ke E8
R6. Realization dari E10 ke E1
R7. Realization dari E17 ke E9
R8. Realization dari E12 ke E3
R9. Realization dari E14 ke E8
R10. Realization dari E15 ke E5
R11. Realization dari E15 ke E8
R12. Realization dari E8 ke E4
R13. Realization dari E16 ke E6
R14. Realization dari E16 ke E9
R15. Realization dari E9 ke E7
R16. Realization dari E11 ke E2
R17. Assignment dari E19 ke E17
R18. Assignment dari E19 ke E15
R19. Assignment dari E19 ke E13
R20. Assignment dari E19 ke E14
R21. Assignment dari E19 ke E16
