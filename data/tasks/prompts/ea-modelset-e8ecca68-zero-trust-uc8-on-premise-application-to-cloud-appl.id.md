Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 14 hubungan.
Judul: Zero Trust UC8 On Premise Application to Cloud Application

Elemen:
E1. Label "UC8 On premise application to cloud application An on premise application requires access to an application hosted within the cloud environment"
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
E16. Grouping "UC8 On Premise Application to Cloud Application - Control Measures"
E17. Grouping "UC8 On Premise Application to Cloud Application - Implemented Control Measures"
E18. Requirement "<<Control Measure>> Applications are verified for proper authentication and authorization before eachsend/connect request" (di dalam E16)
E19. BusinessService "<<Implemented Control Measure>> Microsegmentation" (di dalam E17)
E20. Requirement "<<Control Measure>> Ensure only known, allowed traffic or legitimate application communication is allowed by segmentation" (di dalam E16)
E21. BusinessService "<<Implemented Control Measure>> Single Sign-On (SSO)" (di dalam E17)
E22. Requirement "<<Control Measure>> Allow permissions only on a least privilege bases i.e. deny by default" (di dalam E16)
E23. ApplicationService "<<Implemented Control Measure>> Application Whitelisting and Ring-fencing" (di dalam E17)
E24. Requirement "<<Control Measure>> Continuously log and monitor all traffic between applications and enforce security policies on an ongoing basis" (di dalam E16)
E25. ApplicationService "<<Implemented Control Measure>> API Security" (di dalam E17)
E26. Requirement "<<Control Measure>> Ensure data security through end to end encryption at the application level" (di dalam E16)
E27. ApplicationService "<<Implemented Control Measure>> In-app and session monitoring" (di dalam E17)

Hubungan:
R1. Influence dari E17 ke E8
R2. Realization dari E17 ke E16
R3. Specialization dari E16 ke E12
R4. Realization dari E16 ke E13
R5. Association dari E10 ke E17
R6. Association dari E6 ke E5
R7. Triggering dari E2 ke E3
R8. Association dari E3 ke E8
R9. Triggering dari E3 ke E4
R10. Influence dari E4 ke E5
R11. Association dari E4 ke E8
R12. Association dari E8 ke E10
R13. Realization dari E13 ke E6
R14. Realization dari E12 ke E6
