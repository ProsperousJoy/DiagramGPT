Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 25 hubungan.
Judul: 3.10. HeyBlue User Service - Technology

Elemen:
E1. ApplicationComponent "Identity Manager"
E2. ApplicationComponent "Device Registrator"
E3. ApplicationComponent "Mail Validator"
E4. ApplicationComponent "HeyBlue User Service"
E5. ApplicationComponent "API Gateway"
E6. Artifact "HeyBlue Certificate"
E7. Artifact "HeyBlue Cognito"
E8. Artifact "HeyBlue User Service"
E9. Artifact "HeyBlue API GW"
E10. Node "AWS - us-east-coast-1"
E11. Node "API Gateway" (di dalam E10)
E12. TechnologyCollaboration "AWS EKS" (di dalam E10)
E13. Node "AWS Certificate Manager" (di dalam E10)
E14. Node "AWS Cognito" (di dalam E10)
E15. CommunicationNetwork "ALB" (di dalam E10)
E16. TechnologyService "Fargate Profiles" (di dalam E10)
E17. TechnologyService "User Service AuroraDB" (di dalam E10)
E18. Node "User Service Container" (di dalam E12)
E19. TechnologyService "AWS Certificate Manager" (di dalam E10)
E20. TechnologyService "AWS Cognito" (di dalam E10)
E21. TechnologyService "AWS ALB" (di dalam E10)
E22. Node "User Service Kinesis" (di dalam E10)
E23. TechnologyService "EKS Control Plane" (di dalam E10)
E24. Node "UserDomain Aurora" (di dalam E10)
E25. TechnologyService "AWS API Gateway" (di dalam E10)
E26. TechnologyService "Kinesis Data Streams" (di dalam E10)
E27. TechnologyService "AWS EKS" (di dalam E10)
E28. TechnologyService "AWS Aurora" (di dalam E10)
E29. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Hubungan:
R1. Assignment dari E18 ke E8
R2. Flow dari E18 ke E22
R3. Serving dari E27 ke E12
R4. Flow dari E11 ke E15
R5. Assignment dari E11 ke E9
R6. Serving dari E25 ke E11
R7. Serving dari E19 ke E13
R8. Flow dari E15 ke E12
R9. Serving dari E21 ke E15
R10. Serving dari E26 ke E22
R11. Assignment dari E24 ke E17
R12. Serving dari E28 ke E24
R13. Serving dari E16 ke E12
R14. Serving dari E14 ke E11
R15. Assignment dari E14 ke E7
R16. Serving dari E20 ke E14
R17. Assignment dari E13 ke E6
R18. Serving dari E13 ke E11
R19. Serving dari E17 ke E4
R20. Serving dari E23 ke E16
R21. Realization dari E9 ke E5
R22. Realization dari E7 ke E3
R23. Realization dari E7 ke E2
R24. Realization dari E7 ke E1
R25. Realization dari E8 ke E4
