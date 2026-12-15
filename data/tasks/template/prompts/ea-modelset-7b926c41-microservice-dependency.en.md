Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 33 relationships.
Title: Microservice Dependency

Elements:
E1. ApplicationComponent "Auth Service"
E2. ApplicationService "Profile Management"
E3. ApplicationService "Access Management"
E4. ApplicationComponent "Frontend"
E5. ApplicationService "Load Management"
E6. ApplicationService "AMAL Analysis"
E7. ApplicationService "Payment and Control"
E8. ApplicationService "Team Management"
E9. ApplicationService "Upload Model"
E10. ApplicationService "User Settings Management"
E11. ApplicationService "Organization Settings Management"
E12. ApplicationService "Search Asset"
E13. ApplicationService "Landscape Visualization"
E14. ApplicationService "Organization Management"
E15. ApplicationService "Change Management"
E16. ApplicationService "Project Settings Management"
E17. ApplicationComponent "Model Service"
E18. ApplicationComponent "Analysis Service"
E19. ApplicationComponent "Account Service"
E20. ApplicationComponent "Settings Service"
E21. ApplicationComponent "Library Service"
E22. ApplicationComponent "Organization Service"
E23. ApplicationCollaboration "Load System"

Relationships:
R1. Serving from E18 to E23
R2. Realization from E18 to E6
R3. Serving from E21 to E23
R4. Realization from E21 to E12
R5. Realization from E21 to E13
R6. Realization from E17 to E5
R7. Serving from E17 to E23
R8. Serving from E19 to E23
R9. Realization from E19 to E7
R10. Realization from E19 to E8
R11. Serving from E5 to E4
R12. Realization from E1 to E3
R13. Realization from E1 to E2
R14. Realization from E23 to E9
R15. Serving from E9 to E4
R16. Realization from E20 to E10
R17. Realization from E20 to E11
R18. Serving from E20 to E23
R19. Realization from E20 to E16
R20. Realization from E22 to E15
R21. Realization from E22 to E14
R22. Serving from E22 to E23
R23. Serving from E14 to E4
R24. Serving from E15 to E4
R25. Serving from E10 to E4
R26. Serving from E11 to E4
R27. Serving from E12 to E4
R28. Serving from E13 to E4
R29. Serving from E8 to E4
R30. Serving from E7 to E4
R31. Serving from E6 to E4
R32. Serving from E2 to E4
R33. Serving from E3 to E4
