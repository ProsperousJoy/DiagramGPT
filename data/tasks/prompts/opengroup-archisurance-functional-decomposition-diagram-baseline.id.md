Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 22 hubungan.
Judul: Functional Decomposition Diagram (Baseline)

Elemen:
E1. BusinessActor "Customer"
E2. BusinessActor "Front Office"
E3. BusinessActor "Back Office"
E4. BusinessFunction "Claims Submission" (di dalam E1)
E5. BusinessFunction "Customer Relations" (di dalam E2)
E6. BusinessFunction "Claims" (di dalam E3)
E7. BusinessFunction "Buying Insurance" (di dalam E1)
E8. BusinessFunction "Sales" (di dalam E2)
E9. BusinessFunction "Finance" (di dalam E3)
E10. BusinessFunction "Underwriting" (di dalam E3)
E11. BusinessFunction "Information Provisioning" (di dalam E1)
E12. BusinessFunction "Marketing" (di dalam E2)
E13. BusinessFunction "Investment Management" (di dalam E3)
E14. BusinessFunction "Actuarial" (di dalam E3)
E15. BusinessActor "Shared Service Center"
E16. BusinessActor "Bank"
E17. BusinessFunction "Document Processing" (di dalam E15)
E18. BusinessFunction "Banking" (di dalam E16)

Hubungan:
R1. Flow dari E3 ke E17 "documents"
R2. Flow dari E13 ke E9 "money"
R3. Flow dari E13 ke E18 "money"
R4. Flow dari E9 ke E13 "money"
R5. Flow dari E9 ke E6 "premium payment status"
R6. Flow dari E10 ke E9 "financial obligations"
R7. Flow dari E10 ke E6 "policies"
R8. Flow dari E6 ke E9 "claim payments due"
R9. Flow dari E14 ke E9 "financial risk"
R10. Flow dari E14 ke E10 "premium info"
R11. Flow dari E14 ke E12 "premium info"
R12. Flow dari E4 ke E5 "claims"
R13. Flow dari E7 ke E8 "requests"
R14. Flow dari E11 ke E5 "customer info"
R15. Flow dari E18 ke E13 "money"
R16. Flow dari E17 ke E3 "documents"
R17. Flow dari E5 ke E8 "customer info"
R18. Flow dari E5 ke E6 "claims"
R19. Flow dari E8 ke E7 "policies"
R20. Flow dari E8 ke E9 "new contracts, premiums due"
R21. Flow dari E12 ke E8 "product info"
R22. Flow dari E12 ke E11 "product info"
