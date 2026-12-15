Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 23 hubungan.
Judul: end-to-end-information-exchange

Elemen:
E1. BusinessRole "Data Consumer"
E2. BusinessProcess "Request User Identity" (di dalam E1)
E3. BusinessProcess "Record User Identity" (di dalam E1)
E4. BusinessProcess "Request Explicit User Request" (di dalam E1)
E5. BusinessProcess "Record Explicit User Request" (di dalam E1)
E6. BusinessProcess "Request User Consent" (di dalam E1)
E7. BusinessProcess "Record User Consent" (di dalam E1)
E8. BusinessProcess "Discover Data Provider" (di dalam E1)
E9. BusinessProcess "Request Evidence" (di dalam E1)
E10. BusinessProcess "Receive Evidence" (di dalam E1)
E11. BusinessProcess "Request User Review" (di dalam E1)
E12. BusinessProcess "Process Evidence" (di dalam E1)
E13. BusinessObject "User Identity"
E14. BusinessObject "Explicit User Request"
E15. BusinessObject "User Consent"
E16. BusinessObject "Evidence"
E17. BusinessObject "Evidence Request"
E18. BusinessRole "Identity Provider"
E19. BusinessProcess "Identify User" (di dalam E18)
E20. BusinessProcess "Authenticate User Identity" (di dalam E18)
E21. BusinessRole "Data Provider"
E22. BusinessProcess "Check Request Legitimacy" (di dalam E21)
E23. BusinessProcess "Extract Evidence" (di dalam E21)
E24. BusinessProcess "Transmit Evidence" (di dalam E21)
E25. BusinessRole "User"
E26. BusinessProcess "Provide Identity Claim" (di dalam E25)
E27. BusinessProcess "Provide Explicit Request" (di dalam E25)
E28. BusinessProcess "Provide User Consent" (di dalam E25)
E29. BusinessProcess "Review Evidence" (di dalam E25)

Hubungan:
R1. Flow dari E2 ke E19
R2. Access dengan accessType=Read dari E3 ke E13
R3. Access dengan accessType=Read dari E7 ke E15
R4. Flow dari E6 ke E28
R5. Flow dari E4 ke E27
R6. Access dengan accessType=Read dari E5 ke E14
R7. Flow dari E8 ke E9
R8. Access dengan accessType=Write dari E9 ke E17
R9. Access dengan accessType=Read dari E10 ke E16
R10. Flow dari E11 ke E29
R11. Flow dari E19 ke E26
R12. Access dengan accessType=Write dari E20 ke E13
R13. Flow dari E26 ke E20
R14. Access dengan accessType=Write dari E28 ke E15
R15. Access dengan accessType=Write dari E27 ke E14
R16. Flow dari E29 ke E12
R17. Flow dari E22 ke E23
R18. Access dengan accessType=Read dari E22 ke E17
R19. Flow dari E23 ke E24
R20. Access dengan accessType=Write dari E24 ke E16
R21. Aggregation dari E17 ke E15
R22. Aggregation dari E17 ke E14
R23. Aggregation dari E17 ke E13
