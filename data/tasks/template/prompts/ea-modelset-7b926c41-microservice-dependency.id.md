Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 33 hubungan.
Judul: Microservice Dependency

Elemen:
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

Hubungan:
R1. Serving dari E18 ke E23
R2. Realization dari E18 ke E6
R3. Serving dari E21 ke E23
R4. Realization dari E21 ke E12
R5. Realization dari E21 ke E13
R6. Realization dari E17 ke E5
R7. Serving dari E17 ke E23
R8. Serving dari E19 ke E23
R9. Realization dari E19 ke E7
R10. Realization dari E19 ke E8
R11. Serving dari E5 ke E4
R12. Realization dari E1 ke E3
R13. Realization dari E1 ke E2
R14. Realization dari E23 ke E9
R15. Serving dari E9 ke E4
R16. Realization dari E20 ke E10
R17. Realization dari E20 ke E11
R18. Serving dari E20 ke E23
R19. Realization dari E20 ke E16
R20. Realization dari E22 ke E15
R21. Realization dari E22 ke E14
R22. Serving dari E22 ke E23
R23. Serving dari E14 ke E4
R24. Serving dari E15 ke E4
R25. Serving dari E10 ke E4
R26. Serving dari E11 ke E4
R27. Serving dari E12 ke E4
R28. Serving dari E13 ke E4
R29. Serving dari E8 ke E4
R30. Serving dari E7 ke E4
R31. Serving dari E6 ke E4
R32. Serving dari E2 ke E4
R33. Serving dari E3 ke E4
