Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 31 elemen dan 29 hubungan.
Judul: 3.5. HeyBlue Onboarding Service - Technology

Elemen:
E1. ApplicationComponent "Device Registrator"
E2. ApplicationComponent "Identity Manager"
E3. ApplicationComponent "Mail Validator"
E4. ApplicationComponent "API Gateway"
E5. ApplicationComponent "HeyBlue Onboarding Service"
E6. Artifact "ID Validator Providers"
E7. ApplicationComponent "ID Validator"
E8. Artifact "HeyBlue Certificate"
E9. Artifact "HeyBlue Cognito"
E10. Artifact "HeyBlue API GW"
E11. Artifact "HeyBlue Onboarding Service"
E12. Node "ID Validator Providers"
E13. SystemSoftware "FastAPI"
E14. Node "AWS - us-east-coast-1"
E15. Node "API Gateway" (di dalam E14)
E16. Node "AWS Certificate Manager" (di dalam E14)
E17. Node "AWS Cognito" (di dalam E14)
E18. TechnologyService "AWS API Gateway" (di dalam E14)
E19. CommunicationNetwork "ALB" (di dalam E14)
E20. TechnologyCollaboration "AWS EKS" (di dalam E14)
E21. CommunicationNetwork "outbound network" (di dalam E14)
E22. Node "Onboarding Container" (di dalam E20)
E23. TechnologyService "AWS ALB" (di dalam E14)
E24. TechnologyService "Fargate Profiles" (di dalam E14)
E25. TechnologyService "AWS Certificate Manager" (di dalam E14)
E26. TechnologyService "AWS Cognito" (di dalam E14)
E27. TechnologyService "Kinesis Data Streams" (di dalam E14)
E28. Node "Onboarding Kinesis" (di dalam E14)
E29. TechnologyService "AWS EKS" (di dalam E14)
E30. TechnologyService "EKS Control Plane" (di dalam E14)
E31. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Hubungan:
R1. Flow dari E15 ke E19
R2. Assignment dari E15 ke E10
R3. Flow dari E19 ke E20
R4. Serving dari E23 ke E19
R5. Flow dari E22 ke E17
R6. Assignment dari E22 ke E11
R7. Flow dari E22 ke E28
R8. Flow dari E22 ke E21
R9. Serving dari E29 ke E20
R10. Serving dari E27 ke E28
R11. Serving dari E18 ke E15
R12. Assignment dari E17 ke E9
R13. Serving dari E17 ke E15
R14. Serving dari E26 ke E17
R15. Assignment dari E16 ke E8
R16. Serving dari E16 ke E15
R17. Serving dari E25 ke E16
R18. Flow dari E21 ke E12
R19. Serving dari E24 ke E20
R20. Serving dari E30 ke E24
R21. Realization dari E9 ke E3
R22. Realization dari E9 ke E1
R23. Realization dari E9 ke E2
R24. Assignment dari E12 ke E6
R25. Assignment dari E12 ke E13
R26. Realization dari E10 ke E4
R27. Realization dari E11 ke E5
R28. Realization dari E6 ke E7
R29. Association dari E13 ke E6
