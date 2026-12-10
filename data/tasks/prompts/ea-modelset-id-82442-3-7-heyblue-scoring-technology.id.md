Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 32 elemen dan 30 hubungan.
Judul: 3.7. HeyBlue Scoring - Technology

Elemen:
E1. ApplicationComponent "Identity Manager"
E2. ApplicationComponent "Mail Validator"
E3. ApplicationComponent "Device Registrator"
E4. ApplicationComponent "HeyBlue Scoring"
E5. ApplicationComponent "API Gateway"
E6. Artifact "HeyBlue Certificate"
E7. Artifact "HeyBlue Cognito"
E8. Artifact "HeyBlue Lambda Scoring"
E9. Artifact "HeyBlue BusinessRules Scoring"
E10. Artifact "HeyBlue API GW"
E11. Node "AWS - us-east-coast-1"
E12. Node "API Gateway" (di dalam E11)
E13. TechnologyCollaboration "AWS EKS" (di dalam E11)
E14. Node "AWS Certificate Manager" (di dalam E11)
E15. Node "AWS Cognito" (di dalam E11)
E16. TechnologyService "Scoring DynamoDB" (di dalam E11)
E17. Node "Lambda Scoring" (di dalam E11)
E18. Node "BusinessRules Container" (di dalam E13)
E19. Node "Scoring Kinesis" (di dalam E11)
E20. CommunicationNetwork "ALB" (di dalam E11)
E21. TechnologyService "AWS Certificate Manager" (di dalam E11)
E22. TechnologyService "AWS Cognito" (di dalam E11)
E23. Node "Scoring DynamoDB" (di dalam E11)
E24. TechnologyService "AWS Lambda" (di dalam E11)
E25. TechnologyService "Fargate Profiles" (di dalam E11)
E26. TechnologyService "AWS EKS" (di dalam E11)
E27. TechnologyService "AWS ALB" (di dalam E11)
E28. TechnologyService "AWS API Gateway" (di dalam E11)
E29. TechnologyService "AWS DynamoDB" (di dalam E11)
E30. TechnologyService "EKS Control Plane" (di dalam E11)
E31. TechnologyService "Kinesis Data Streams" (di dalam E11)
E32. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Hubungan:
R1. Flow dari E12 ke E20
R2. Assignment dari E12 ke E10
R3. Serving dari E28 ke E12
R4. Assignment dari E18 ke E9
R5. Flow dari E18 ke E19
R6. Serving dari E15 ke E12
R7. Assignment dari E15 ke E7
R8. Serving dari E22 ke E15
R9. Assignment dari E14 ke E6
R10. Serving dari E14 ke E12
R11. Serving dari E21 ke E14
R12. Serving dari E17 ke E12
R13. Assignment dari E17 ke E8
R14. Flow dari E17 ke E18
R15. Serving dari E24 ke E17
R16. Serving dari E26 ke E13
R17. Serving dari E25 ke E13
R18. Serving dari E30 ke E25
R19. Serving dari E31 ke E19
R20. Assignment dari E23 ke E16
R21. Serving dari E29 ke E23
R22. Serving dari E16 ke E4
R23. Flow dari E20 ke E13
R24. Serving dari E27 ke E20
R25. Realization dari E7 ke E3
R26. Realization dari E7 ke E1
R27. Realization dari E7 ke E2
R28. Realization dari E8 ke E4
R29. Realization dari E9 ke E4
R30. Realization dari E10 ke E5
