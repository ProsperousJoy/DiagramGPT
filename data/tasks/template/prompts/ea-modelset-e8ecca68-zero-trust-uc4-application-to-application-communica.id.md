Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 14 hubungan.
Judul: Zero Trust UC4 Application to Application Communication

Elemen:
E1. Label "UC4 Application to Application Communication Application to application access or inter server communication within the enterprise."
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
E16. Grouping "UC4 Application to Application Communication - Implemented Control Measures"
E17. Grouping "UC4 Application to Application Communication - Control Measure"
E18. Requirement "<<Control Measure>> Server to server communication should be restricted (default deny) to only approvedinter application, server or hosts communication" (di dalam E17)
E19. BusinessService "<<Implemented Control Measure>> Microsegmentation" (di dalam E16)
E20. Requirement "<<Control Measure>> Applications should be grouped into different zones (micro perimeters) based on the risk level and data within the application" (di dalam E17)
E21. BusinessService "<<Implemented Control Measure>> Single Sign-On (SSO)" (di dalam E16)
E22. BusinessService "<<Implemented Control Measure>> Network policies aligned to app micro segments" (di dalam E16)
E23. Requirement "<<Control Measure>> Apply application level segmentation policies" (di dalam E17)
E24. ApplicationService "<<Implemented Control Measure>> In-app and session monitoring" (di dalam E16)
E25. Requirement "<<Control Measure>> Application segmentation should apply regardless of the physical location of the application" (di dalam E17)

Hubungan:
R1. Influence dari E16 ke E8
R2. Realization dari E16 ke E17
R3. Specialization dari E17 ke E12
R4. Realization dari E17 ke E13
R5. Association dari E10 ke E16
R6. Association dari E6 ke E5
R7. Triggering dari E2 ke E3
R8. Association dari E3 ke E8
R9. Triggering dari E3 ke E4
R10. Association dari E4 ke E8
R11. Influence dari E4 ke E5
R12. Association dari E8 ke E10
R13. Realization dari E13 ke E6
R14. Realization dari E12 ke E6
