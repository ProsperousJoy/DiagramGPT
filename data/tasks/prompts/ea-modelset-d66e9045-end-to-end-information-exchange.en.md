Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 23 relationships.
Title: end-to-end-information-exchange

Elements:
E1. BusinessRole "Data Consumer"
E2. BusinessProcess "Request User Identity" (inside E1)
E3. BusinessProcess "Record User Identity" (inside E1)
E4. BusinessProcess "Request Explicit User Request" (inside E1)
E5. BusinessProcess "Record Explicit User Request" (inside E1)
E6. BusinessProcess "Request User Consent" (inside E1)
E7. BusinessProcess "Record User Consent" (inside E1)
E8. BusinessProcess "Discover Data Provider" (inside E1)
E9. BusinessProcess "Request Evidence" (inside E1)
E10. BusinessProcess "Receive Evidence" (inside E1)
E11. BusinessProcess "Request User Review" (inside E1)
E12. BusinessProcess "Process Evidence" (inside E1)
E13. BusinessObject "User Identity"
E14. BusinessObject "Explicit User Request"
E15. BusinessObject "User Consent"
E16. BusinessObject "Evidence"
E17. BusinessObject "Evidence Request"
E18. BusinessRole "Identity Provider"
E19. BusinessProcess "Identify User" (inside E18)
E20. BusinessProcess "Authenticate User Identity" (inside E18)
E21. BusinessRole "Data Provider"
E22. BusinessProcess "Check Request Legitimacy" (inside E21)
E23. BusinessProcess "Extract Evidence" (inside E21)
E24. BusinessProcess "Transmit Evidence" (inside E21)
E25. BusinessRole "User"
E26. BusinessProcess "Provide Identity Claim" (inside E25)
E27. BusinessProcess "Provide Explicit Request" (inside E25)
E28. BusinessProcess "Provide User Consent" (inside E25)
E29. BusinessProcess "Review Evidence" (inside E25)

Relationships:
R1. Flow from E2 to E19
R2. Access with accessType=Read from E3 to E13
R3. Access with accessType=Read from E7 to E15
R4. Flow from E6 to E28
R5. Flow from E4 to E27
R6. Access with accessType=Read from E5 to E14
R7. Flow from E8 to E9
R8. Access with accessType=Write from E9 to E17
R9. Access with accessType=Read from E10 to E16
R10. Flow from E11 to E29
R11. Flow from E19 to E26
R12. Access with accessType=Write from E20 to E13
R13. Flow from E26 to E20
R14. Access with accessType=Write from E28 to E15
R15. Access with accessType=Write from E27 to E14
R16. Flow from E29 to E12
R17. Flow from E22 to E23
R18. Access with accessType=Read from E22 to E17
R19. Flow from E23 to E24
R20. Access with accessType=Write from E24 to E16
R21. Aggregation from E17 to E15
R22. Aggregation from E17 to E14
R23. Aggregation from E17 to E13
