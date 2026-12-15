Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 14 hubungan.
Judul: Zero Trust UC7 API Management

Elemen:
E1. Label "UC7 API Management The user/device/third party application API calls made to the Government of Canada applications"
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
E16. Grouping "UC7 API Management - Control Measures"
E17. Requirement "<<Control Measure>>Enable identity context in the API traffic to authenticate all packets to the application (or service) whether the APIs are internal or external to the domain" (di dalam E16)
E18. Grouping "UC7 API Management - Implemented Control Measures"
E19. Requirement "<<Control Measure>> Authentication using user identity, app identity, device identity" (di dalam E16)
E20. ApplicationService "<<Implemented Control Measure>> Application Whitelisting and Ring-fencing" (di dalam E18)
E21. Requirement "<<Control Measure>>Enable throttling and cache" (di dalam E16)
E22. BusinessService "<<Implemented Control Measure>> API (Application Programming Interface) Gateway" (di dalam E18)

Hubungan:
R1. Association dari E10 ke E18
R2. Association dari E6 ke E5
R3. Realization dari E16 ke E13
R4. Specialization dari E16 ke E12
R5. Triggering dari E2 ke E3
R6. Association dari E3 ke E8
R7. Triggering dari E3 ke E4
R8. Association dari E4 ke E8
R9. Influence dari E4 ke E5
R10. Association dari E8 ke E10
R11. Realization dari E13 ke E6
R12. Realization dari E12 ke E6
R13. Influence dari E18 ke E8
R14. Realization dari E18 ke E16
