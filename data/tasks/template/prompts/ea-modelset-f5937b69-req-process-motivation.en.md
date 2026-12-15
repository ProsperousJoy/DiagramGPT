Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 33 elements and 38 relationships.
Title: req-process-motivation

Elements:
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
E13. BusinessProcess "Authenticate User" (inside E10)
E14. BusinessProcess "Identify Required Evidence" (inside E10)
E15. BusinessProcess "Ask User Confirmation for Evidence Retrieval" (inside E10)
E16. BusinessProcess "Find DP and Request Evidence from DP" (inside E10)
E17. BusinessProcess "Process Evidence" (inside E10)
E18. BusinessObject "User Identity" (inside E10)
E19. BusinessObject "User Explicit Request"
E20. BusinessObject "Evidence Request"
E21. BusinessObject "Evidence"
E22. BusinessProcess "Provide Evidence"
E23. BusinessRole "Data Provider"
E24. BusinessObject "User Data" (inside E22)
E25. BusinessProcess "Check Legitimacy of Evidence Request" (inside E22)
E26. BusinessProcess "Authorize User to Access Evidence" (inside E22)
E27. BusinessProcess "Extract Data for User" (inside E22)
E28. BusinessProcess "Issue Evidence to Requesting CA" (inside E22)
E29. Requirement "DP processes request for Evidence"
E30. Requirement "DP checks legal conformity"
E31. Requirement "Confidentiality of Evidence is guaranteed"
E32. Requirement "DP transmits requested Evidence"
E33. Requirement "DP validates User is authorized"

Relationships:
R1. Realization from E10 to E7
R2. Flow from E15 to E16
R3. Access with accessType=Write from E15 to E19
R4. Realization from E15 to E3
R5. Realization from E15 to E2
R6. Flow from E16 to E17
R7. Access with accessType=Write from E16 to E20
R8. Realization from E16 to E4
R9. Access with accessType=Read from E17 to E21
R10. Realization from E17 to E5
R11. Realization from E17 to E6
R12. Flow from E13 to E14
R13. Access with accessType=Write from E13 to E18
R14. Realization from E13 to E1
R15. Flow from E14 to E15
R16. Aggregation from E20 to E19
R17. Aggregation from E20 to E18
R18. Aggregation from E21 to E24
R19. Access with accessType=Read from E22 to E20
R20. Realization from E22 to E29
R21. Realization from E25 to E30
R22. Flow from E25 to E26
R23. Flow from E27 to E28
R24. Access with accessType=Write from E27 to E24
R25. Access with accessType=Write from E28 to E21
R26. Realization from E28 to E32
R27. Realization from E28 to E6
R28. Flow from E26 to E27
R29. Realization from E26 to E33
R30. Access with accessType=Read from E26 to E18
R31. Assignment from E11 to E10
R32. Assignment from E23 to E22
R33. Serving from E7 to E8
R34. Assignment from E9 to E8
R35. Assignment from E12 to E11
R36. Assignment from E12 to E23
R37. Influence from E1 to E2
R38. Influence from E33 to E31
