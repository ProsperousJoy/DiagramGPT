Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 8 hubungan.
Judul: DevOps en tools

Elemen:
E1. BusinessProcess "Development"
E2. BusinessProcess "Operations"
E3. BusinessProcess "Plan" (di dalam E1)
E4. BusinessProcess "Release" (di dalam E2)
E5. ApplicationComponent "Projectmanagementcomponent" (di dalam E3)
E6. ApplicationComponent "Kantoorautomatiseringcomponent" (di dalam E3)
E7. ApplicationComponent "Software-releasecomponent" (di dalam E4)
E8. ApplicationComponent "Architectuur- en ontwerpcomponent" (di dalam E3)
E9. BusinessProcess "Develop" (di dalam E1)
E10. BusinessProcess "Deploy" (di dalam E2)
E11. SystemSoftware "Code editor" (di dalam E9)
E12. SystemSoftware "Versiebeheertool" (di dalam E9)
E13. SystemSoftware "Sleutelbeheercomponent" (di dalam E10)
E14. SystemSoftware "Code scanner" (di dalam E9)
E15. SystemSoftware "Deploymentcomponent" (di dalam E10)
E16. BusinessProcess "Build" (di dalam E1)
E17. BusinessProcess "Operate & Monitor" (di dalam E2)
E18. SystemSoftware "CI/CD-tool" (di dalam E10)
E19. SystemSoftware "Vulnerability scan-component" (di dalam E16)
E20. SystemSoftware "Monitorcomponent" (di dalam E17)
E21. SystemSoftware "Containerisatietool" (di dalam E16)
E22. SystemSoftware "Buildtool" (di dalam E16)
E23. SystemSoftware "SIEM-component" (di dalam E17)
E24. BusinessProcess "Test" (di dalam E1)
E25. BusinessProcess "Secure & Feedback" (di dalam E2)
E26. SystemSoftware "Pentest component" (di dalam E24)
E27. ApplicationComponent "Helpdeskcomponent" (di dalam E25)
E28. ApplicationComponent "IT-objectencomponent" (di dalam E25)
E29. SystemSoftware "Testtool" (di dalam E24)

Hubungan:
R1. Triggering dari E3 ke E9
R2. Triggering dari E16 ke E24
R3. Triggering dari E24 ke E4
R4. Triggering dari E9 ke E16
R5. Triggering dari E17 ke E25
R6. Triggering dari E25 ke E3
R7. Triggering dari E4 ke E10
R8. Triggering dari E10 ke E17
