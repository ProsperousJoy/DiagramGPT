Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 14 hubungan.
Judul: Zero Trust UC2 Administrator access through managed devices

Elemen:
E1. Label "UC2 Administrator access through managed devices An administrator requires access to an enterprise resource to perform administrative tasks such as application configuration, patching, infrastructure configuration changes, etc., via a managed device."
E2. BusinessRole "<<Threat Agent>> Attacker"
E3. BusinessEvent "Threat Event"
E4. BusinessEvent "Loss Event"
E5. Assessment "Risk"
E6. Grouping "Zero Trust Control Objectives"
E7. Goal "<<Control Objective>> Enabling the establishment of a secure and resilient enterprise digital security ecosystem in which government services are delivered safely and securely" (di dalam E6)
E8. Assessment "Vunerability"
E9. Goal "<<Control Objective>> Providing a secure platform that ensures safety and protection of systems and data" (di dalam E6)
E10. Grouping "Zero Trust Assets"
E11. Resource "<<Asset at Risk>> Data" (di dalam E10)
E12. Requirement "<<Security Requirement>> Zero Trust Requirements"
E13. Principle "<<Security Principle>> Zero Trust Principles"
E14. Resource "<<Asset at Risk>> Application" (di dalam E10)
E15. Resource "<<Asset at Risk>> Reputation" (di dalam E10)
E16. Grouping "UC2 Administrator access through managed devices - Implemented Control Measures"
E17. Grouping "UC2 Administrator access through managed devices - Control Measures"
E18. Requirement "<<Control Measure>> Privileged access for admin purposes should be leveraged by a centralized PAM solution" (di dalam E17)
E19. BusinessService "<<Implemented Control Measure>> Multi-factor authentication (MFA)" (di dalam E16)
E20. Requirement "<<Control Measure>> Users authentication should be enhanced with the use of MFA" (di dalam E17)
E21. ApplicationService "<<Implemented Control Measure>> In-app and session monitoring" (di dalam E16)
E22. Requirement "<<Control Measure>> Continuous monitoring of user actions for abnormal behavior" (di dalam E17)
E23. ApplicationService "<<Implemented Control Measure>> Identity Provider" (di dalam E16)
E24. Requirement "<<Control Measure>> Least privilege principle in place for permissions within the enterprise resources" (di dalam E17)
E25. ApplicationService "<<Implemented Control Measure>> Conditional access policies" (di dalam E16)
E26. ApplicationService "<<Implemented Control Measure>> Least privilege access" (di dalam E16)

Hubungan:
R1. Realization dari E16 ke E17
R2. Association dari E16 ke E10
R3. Influence dari E16 ke E8
R4. Specialization dari E17 ke E12
R5. Realization dari E17 ke E13
R6. Association dari E6 ke E5
R7. Triggering dari E2 ke E3
R8. Association dari E3 ke E8
R9. Triggering dari E3 ke E4
R10. Association dari E4 ke E8
R11. Influence dari E4 ke E5
R12. Association dari E8 ke E10
R13. Realization dari E13 ke E6
R14. Realization dari E12 ke E6
