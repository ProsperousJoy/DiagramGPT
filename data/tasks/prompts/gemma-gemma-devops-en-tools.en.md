Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 8 relationships.
Title: DevOps en tools

Elements:
E1. BusinessProcess "Development"
E2. BusinessProcess "Operations"
E3. BusinessProcess "Plan" (inside E1)
E4. BusinessProcess "Release" (inside E2)
E5. ApplicationComponent "Projectmanagementcomponent" (inside E3)
E6. ApplicationComponent "Kantoorautomatiseringcomponent" (inside E3)
E7. ApplicationComponent "Software-releasecomponent" (inside E4)
E8. ApplicationComponent "Architectuur- en ontwerpcomponent" (inside E3)
E9. BusinessProcess "Develop" (inside E1)
E10. BusinessProcess "Deploy" (inside E2)
E11. SystemSoftware "Code editor" (inside E9)
E12. SystemSoftware "Versiebeheertool" (inside E9)
E13. SystemSoftware "Sleutelbeheercomponent" (inside E10)
E14. SystemSoftware "Code scanner" (inside E9)
E15. SystemSoftware "Deploymentcomponent" (inside E10)
E16. BusinessProcess "Build" (inside E1)
E17. BusinessProcess "Operate & Monitor" (inside E2)
E18. SystemSoftware "CI/CD-tool" (inside E10)
E19. SystemSoftware "Vulnerability scan-component" (inside E16)
E20. SystemSoftware "Monitorcomponent" (inside E17)
E21. SystemSoftware "Containerisatietool" (inside E16)
E22. SystemSoftware "Buildtool" (inside E16)
E23. SystemSoftware "SIEM-component" (inside E17)
E24. BusinessProcess "Test" (inside E1)
E25. BusinessProcess "Secure & Feedback" (inside E2)
E26. SystemSoftware "Pentest component" (inside E24)
E27. ApplicationComponent "Helpdeskcomponent" (inside E25)
E28. ApplicationComponent "IT-objectencomponent" (inside E25)
E29. SystemSoftware "Testtool" (inside E24)

Relationships:
R1. Triggering from E3 to E9
R2. Triggering from E16 to E24
R3. Triggering from E24 to E4
R4. Triggering from E9 to E16
R5. Triggering from E17 to E25
R6. Triggering from E25 to E3
R7. Triggering from E4 to E10
R8. Triggering from E10 to E17
