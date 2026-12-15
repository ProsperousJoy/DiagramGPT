Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 34 elements and 14 relationships.
Title: Zero Trust UC1 Authorized User Access

Elements:
E1. Label "UC1 Authorized User Access An authorized user needs secure access to a corporate application/resource from anywhere (i.e. outside the enterprise or within the enterprise) via a company managed device. The corporate application can either be on premise or in the cloud."
E2. BusinessRole "<<Threat Agent>> Attacker"
E3. BusinessEvent "Threat Event"
E4. BusinessEvent "Loss Event"
E5. Assessment "Risk"
E6. Grouping "Zero Trust Control Objectives"
E7. Goal "<<Control Objective>> Enabling the establishment of a secure and resilient enterprise digital security ecosystem in which government services are delivered safely and securely" (inside E6)
E8. Assessment "Vunerability"
E9. Goal "<<Control Objective>> Providing a secure platform that ensures safety and protection of systems and data" (inside E6)
E10. Grouping "Zero Trust Assets"
E11. Resource "<<Asset at Risk>> Data" (inside E10)
E12. Requirement "<<Security Requirement>> Zero Trust Requirements"
E13. Principle "<<Security Principle>> Zero Trust Principles"
E14. Resource "<<Asset at Risk>> Application" (inside E10)
E15. Resource "<<Asset at Risk>> Reputation" (inside E10)
E16. Grouping "UC1 Authorized User Access"
E17. Grouping "UC1 Authorized User Access- Implemented Control Measures"
E18. Requirement "<<Control Measure>> Reliable authentication of users and devices prior to granting access to the specific enterprise application" (inside E16)
E19. BusinessService "<<Implemented Control Measure>> Single Sign-On (SSO)" (inside E17)
E20. ApplicationService "<<Implemented Control Measure>> In-app and session monitoring" (inside E17)
E21. Requirement "<<Control Measure>> Users should not access an application until sufficient level of trust is established" (inside E16)
E22. BusinessService "<<Implemented Control Measure>> Multi-factor authentication (MFA)" (inside E17)
E23. ApplicationService "<<Implemented Control Measure>> Conditional access policies" (inside E17)
E24. Requirement "<<Control Measure>> Users authentication should be enhanced with the use of MFA" (inside E16)
E25. BusinessService "<<Implemented Control Measure>> User Entity Behavior Analytics (UEBA)" (inside E17)
E26. ApplicationService "<<Implemented Control Measure>> Automated remediation" (inside E17)
E27. Requirement "<<Control Measure>> Least privilege authorization in place for in app permissions" (inside E16)
E28. BusinessService "<<Implemented Control Measure>> Data Loss Prevention (DLP)" (inside E17)
E29. ApplicationService "<<Implemented Control Measure>> Device directory" (inside E17)
E30. Requirement "<<Control Measure>> Continuous monitoring of user actions for abnormal behavior" (inside E16)
E31. ApplicationService "<<Implemented Control Measure>> End-to-end encryption" (inside E17)
E32. ApplicationService "<<Implemented Control Measure>> Endpoint protection" (inside E17)
E33. Requirement "<<Control Measure>> Encrypted traffic between authorized user and enterprise resource" (inside E16)
E34. Requirement "<<Control Measure>> Ensure real time assessment of device security prior to granting access to enterpriseresources" (inside E16)

Relationships:
R1. Realization from E17 to E16
R2. Association from E17 to E10
R3. Influence from E17 to E8
R4. Association from E6 to E5
R5. Triggering from E2 to E3
R6. Triggering from E3 to E4
R7. Association from E3 to E8
R8. Association from E4 to E8
R9. Influence from E4 to E5
R10. Association from E8 to E10
R11. Realization from E13 to E6
R12. Realization from E12 to E6
R13. Specialization from E16 to E12
R14. Realization from E16 to E13
