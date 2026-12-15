Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 33 elemen dan 38 hubungan.
Judul: req-process-motivation

Elemen:
E1. Requirement "DC authenticates User"
E2. Requirement "DC proves explicit User request"
E3. Requirement "Request for Evidence initiated by User"
E4. Requirement "DC request Evidence from DP"
E5. Requirement "DC processes retrieved Evidence"
E6. Requirement "User previews Evidence"
E7. BusinessService "Public eService"
E8. BusinessRole "User"
E9. BusinessActor "Legal Entity"
E10. BusinessProcess "Execute Once Only Principle"
E11. BusinessRole "Data Consumer"
E12. BusinessActor "Competent Authority"
E13. BusinessProcess "Authenticate User" (di dalam E10)
E14. BusinessProcess "Identify Required Evidence" (di dalam E10)
E15. BusinessProcess "Ask User Confirmation for Evidence Retrieval" (di dalam E10)
E16. BusinessProcess "Find DP and Request Evidence from DP" (di dalam E10)
E17. BusinessProcess "Process Evidence" (di dalam E10)
E18. BusinessObject "User Identity" (di dalam E10)
E19. BusinessObject "User Explicit Request"
E20. BusinessObject "Evidence Request"
E21. BusinessObject "Evidence"
E22. BusinessProcess "Provide Evidence"
E23. BusinessRole "Data Provider"
E24. BusinessObject "User Data" (di dalam E22)
E25. BusinessProcess "Check Legitimacy of Evidence Request" (di dalam E22)
E26. BusinessProcess "Authorize User to Access Evidence" (di dalam E22)
E27. BusinessProcess "Extract Data for User" (di dalam E22)
E28. BusinessProcess "Issue Evidence to Requesting CA" (di dalam E22)
E29. Requirement "DP processes request for Evidence"
E30. Requirement "DP checks legal conformity"
E31. Requirement "Confidentiality of Evidence is guaranteed"
E32. Requirement "DP transmits requested Evidence"
E33. Requirement "DP validates User is authorized"

Hubungan:
R1. Realization dari E10 ke E7
R2. Flow dari E15 ke E16
R3. Access dengan accessType=Write dari E15 ke E19
R4. Realization dari E15 ke E3
R5. Realization dari E15 ke E2
R6. Flow dari E16 ke E17
R7. Access dengan accessType=Write dari E16 ke E20
R8. Realization dari E16 ke E4
R9. Access dengan accessType=Read dari E17 ke E21
R10. Realization dari E17 ke E5
R11. Realization dari E17 ke E6
R12. Flow dari E13 ke E14
R13. Access dengan accessType=Write dari E13 ke E18
R14. Realization dari E13 ke E1
R15. Flow dari E14 ke E15
R16. Aggregation dari E20 ke E19
R17. Aggregation dari E20 ke E18
R18. Aggregation dari E21 ke E24
R19. Access dengan accessType=Read dari E22 ke E20
R20. Realization dari E22 ke E29
R21. Realization dari E25 ke E30
R22. Flow dari E25 ke E26
R23. Flow dari E27 ke E28
R24. Access dengan accessType=Write dari E27 ke E24
R25. Access dengan accessType=Write dari E28 ke E21
R26. Realization dari E28 ke E32
R27. Realization dari E28 ke E6
R28. Flow dari E26 ke E27
R29. Realization dari E26 ke E33
R30. Access dengan accessType=Read dari E26 ke E18
R31. Assignment dari E11 ke E10
R32. Assignment dari E23 ke E22
R33. Serving dari E7 ke E8
R34. Assignment dari E9 ke E8
R35. Assignment dari E12 ke E11
R36. Assignment dari E12 ke E23
R37. Influence dari E1 ke E2
R38. Influence dari E33 ke E31
