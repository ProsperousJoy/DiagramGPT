Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 32 elemen dan 27 hubungan.
Judul: 3.9. HeyBlue User Catalog - Technology

Elemen:
E1. ApplicationComponent "Device Registrator"
E2. ApplicationComponent "Identity Manager"
E3. ApplicationComponent "Mail Validator"
E4. ApplicationComponent "API Gateway"
E5. ApplicationComponent "ID Validator Providers"
E6. ApplicationComponent "HeyBlue Catalog Service"
E7. Artifact "HeyBlue Certificate"
E8. Artifact "HeyBlue Cognito"
E9. Artifact "HeyBlue API GW"
E10. Artifact "HeyBlue Web"
E11. Node "UserCatalog Providers"
E12. Artifact "HeyBlue User Catalog"
E13. Node "AWS - us-east-coast-1"
E14. Node "API Gateway" (di dalam E13)
E15. Node "AWS Certificate Manager" (di dalam E13)
E16. Node "AWS Cognito" (di dalam E13)
E17. CommunicationNetwork "ALB" (di dalam E13)
E18. TechnologyCollaboration "AWS EKS" (di dalam E13)
E19. TechnologyService "Fargate Profiles" (di dalam E13)
E20. TechnologyService "UserCatalog DynamoDB" (di dalam E13)
E21. Node "UserCatalog Job" (di dalam E18)
E22. Node "UserCatalog Container" (di dalam E18)
E23. TechnologyService "AWS Certificate Manager" (di dalam E13)
E24. TechnologyService "AWS Cognito" (di dalam E13)
E25. TechnologyService "AWS ALB" (di dalam E13)
E26. TechnologyService "EKS Control Plane" (di dalam E13)
E27. Node "UserCatalog DynamoDB" (di dalam E13)
E28. CommunicationNetwork "outbound network" (di dalam E13)
E29. TechnologyService "AWS EKS" (di dalam E13)
E30. TechnologyService "AWS API Gateway" (di dalam E13)
E31. TechnologyService "AWS DynamoDB" (di dalam E13)
E32. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Hubungan:
R1. Flow dari E14 ke E17
R2. Assignment dari E14 ke E9
R3. Flow dari E17 ke E18
R4. Serving dari E25 ke E17
R5. Assignment dari E22 ke E12
R6. Flow dari E21 ke E28
R7. Serving dari E29 ke E18
R8. Assignment dari E27 ke E20
R9. Serving dari E19 ke E18
R10. Serving dari E26 ke E19
R11. Serving dari E31 ke E27
R12. Flow dari E28 ke E11
R13. Serving dari E30 ke E14
R14. Serving dari E16 ke E14
R15. Assignment dari E16 ke E8
R16. Serving dari E24 ke E16
R17. Assignment dari E15 ke E7
R18. Serving dari E15 ke E14
R19. Serving dari E23 ke E15
R20. Serving dari E20 ke E6
R21. Assignment dari E11 ke E10
R22. Realization dari E8 ke E2
R23. Realization dari E8 ke E1
R24. Realization dari E8 ke E3
R25. Realization dari E12 ke E6
R26. Realization dari E9 ke E4
R27. Realization dari E10 ke E5
