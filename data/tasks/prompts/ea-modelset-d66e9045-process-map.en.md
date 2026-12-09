Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 30 relationships.
Title: Process Map

Elements:
E1. BusinessRole "Data Consumer"
E2. BusinessRole "Deputy Data Subject"
E3. BusinessRole "Identity Provider"
E4. BusinessRole "Data Mapper"
E5. BusinessRole "Data Discoverer"
E6. BusinessInteraction "Subscribe to Data Change"
E7. BusinessInteraction "Request Subscription to Data" (inside E6)
E8. BusinessInteraction "Locate Data Provider" (inside E6)
E9. BusinessInteraction "Transform to DP Data" (inside E6)
E10. BusinessProcess "Register Data Subscription" (inside E6)
E11. BusinessRole "Data Notifier"
E12. BusinessInteraction "Notify Data Change"
E13. BusinessInteraction "Publish Data Change" (inside E12)
E14. BusinessProcess "Look up Subscribers" (inside E12)
E15. BusinessInteraction "Transform to DC Data" (inside E12)
E16. BusinessInteraction "Notify Subscribers" (inside E12)
E17. BusinessRole "Data Provider"
E18. BusinessInteraction "Provide Data to DC"
E19. BusinessProcess "Authorize DC to Access Data" (inside E18)
E20. BusinessInteraction "Consent Data Provision to DC" (inside E18)
E21. BusinessProcess "Gather Data" (inside E18)
E22. BusinessProcess "Deliver Data to DC" (inside E18)
E23. BusinessRole "Data Owner"
E24. BusinessInteraction "Publish DP Capability"
E25. BusinessInteraction "Publish Supported Data" (inside E24)
E26. BusinessInteraction "Transform Data" (inside E24)
E27. BusinessProcess "Register DP Capability" (inside E24)

Relationships:
R1. Assignment from E1 to E7
R2. Assignment from E1 to E16
R3. Assignment from E17 to E13
R4. Assignment from E17 to E19
R5. Assignment from E17 to E20
R6. Assignment from E17 to E21
R7. Assignment from E17 to E22
R8. Assignment from E11 to E9
R9. Assignment from E11 to E8
R10. Assignment from E11 to E10
R11. Assignment from E11 to E7
R12. Assignment from E11 to E14
R13. Assignment from E11 to E13
R14. Assignment from E11 to E15
R15. Assignment from E11 to E16
R16. Flow from E25 to E26
R17. Flow from E26 to E27
R18. Flow from E9 to E10
R19. Flow from E8 to E9
R20. Flow from E7 to E8
R21. Flow from E14 to E15
R22. Flow from E15 to E16
R23. Flow from E13 to E14
R24. Assignment from E4 to E9
R25. Assignment from E5 to E8
R26. Assignment from E4 to E15
R27. Flow from E19 to E20
R28. Flow from E20 to E21
R29. Flow from E21 to E22
R30. Assignment from E23 to E20
