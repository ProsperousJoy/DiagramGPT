Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 34 elemen dan 14 hubungan.
Judul: Zero Trust UC1 Authorized User Access

Elemen:
E1. Label "UC1 Authorized User Access An authorized user needs secure access to a corporate application/resource from anywhere (i.e. outside the enterprise or within the enterprise) via a company managed device. The corporate application can either be on premise or in the cloud."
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
E16. Grouping "UC1 Authorized User Access"
E17. Grouping "UC1 Authorized User Access- Implemented Control Measures"
E18. Requirement "<<Control Measure>> Reliable authentication of users and devices prior to granting access to the specific enterprise application" (di dalam E16)
E19. BusinessService "<<Implemented Control Measure>> Single Sign-On (SSO)" (di dalam E17)
E20. ApplicationService "<<Implemented Control Measure>> In-app and session monitoring" (di dalam E17)
E21. Requirement "<<Control Measure>> Users should not access an application until sufficient level of trust is established" (di dalam E16)
E22. BusinessService "<<Implemented Control Measure>> Multi-factor authentication (MFA)" (di dalam E17)
E23. ApplicationService "<<Implemented Control Measure>> Conditional access policies" (di dalam E17)
E24. Requirement "<<Control Measure>> Users authentication should be enhanced with the use of MFA" (di dalam E16)
E25. BusinessService "<<Implemented Control Measure>> User Entity Behavior Analytics (UEBA)" (di dalam E17)
E26. ApplicationService "<<Implemented Control Measure>> Automated remediation" (di dalam E17)
E27. Requirement "<<Control Measure>> Least privilege authorization in place for in app permissions" (di dalam E16)
E28. BusinessService "<<Implemented Control Measure>> Data Loss Prevention (DLP)" (di dalam E17)
E29. ApplicationService "<<Implemented Control Measure>> Device directory" (di dalam E17)
E30. Requirement "<<Control Measure>> Continuous monitoring of user actions for abnormal behavior" (di dalam E16)
E31. ApplicationService "<<Implemented Control Measure>> End-to-end encryption" (di dalam E17)
E32. ApplicationService "<<Implemented Control Measure>> Endpoint protection" (di dalam E17)
E33. Requirement "<<Control Measure>> Encrypted traffic between authorized user and enterprise resource" (di dalam E16)
E34. Requirement "<<Control Measure>> Ensure real time assessment of device security prior to granting access to enterpriseresources" (di dalam E16)

Hubungan:
R1. Realization dari E17 ke E16
R2. Association dari E17 ke E10
R3. Influence dari E17 ke E8
R4. Association dari E6 ke E5
R5. Triggering dari E2 ke E3
R6. Triggering dari E3 ke E4
R7. Association dari E3 ke E8
R8. Association dari E4 ke E8
R9. Influence dari E4 ke E5
R10. Association dari E8 ke E10
R11. Realization dari E13 ke E6
R12. Realization dari E12 ke E6
R13. Specialization dari E16 ke E12
R14. Realization dari E16 ke E13
