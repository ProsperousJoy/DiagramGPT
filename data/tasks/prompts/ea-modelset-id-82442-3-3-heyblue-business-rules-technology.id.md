Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 37 elemen dan 36 hubungan.
Judul: 3.3. HeyBlue Business Rules - Technology

Elemen:
E1. ApplicationComponent "Identity Manager"
E2. ApplicationComponent "API Gateway"
E3. ApplicationComponent "HeyBlue Scoring"
E4. ApplicationComponent "HeyBlue Business Rules"
E5. ApplicationComponent "HeyBlue Content Manager"
E6. Artifact "HeyBlue Certificate"
E7. Artifact "HeyBlue Cognito"
E8. Artifact "HeyBlue API GW"
E9. Artifact "HeyBlue Lambda Scoring"
E10. Artifact "HeyBlue BusinessRules Scoring"
E11. Artifact "HeyBlue CloudFront"
E12. Node "AWS - us-east-coast-1"
E13. Node "API Gateway" (di dalam E12)
E14. TechnologyCollaboration "AWS EKS" (di dalam E12)
E15. Node "AWS Cognito" (di dalam E12)
E16. TechnologyService "AWS API Gateway" (di dalam E12)
E17. Node "Lambda Scoring" (di dalam E12)
E18. TechnologyService "Fargate Profiles" (di dalam E12)
E19. TechnologyService "BusinessRules DynamoDB" (di dalam E12)
E20. TechnologyService "Content Manager S3" (di dalam E12)
E21. Node "Content Manager CloudFront" (di dalam E12)
E22. Node "BusinessRules Container" (di dalam E14)
E23. CommunicationNetwork "ALB" (di dalam E12)
E24. TechnologyService "AWS Cognito" (di dalam E12)
E25. TechnologyService "AWS Lambda" (di dalam E12)
E26. TechnologyService "EKS Control Plane" (di dalam E12)
E27. Node "BusinessRules DynamoDB" (di dalam E12)
E28. Node "Content Manager S3" (di dalam E12)
E29. TechnologyService "AWS CloudFront" (di dalam E12)
E30. Node "AWS Certificate Manager" (di dalam E12)
E31. TechnologyService "AWS Certificate Manager" (di dalam E12)
E32. TechnologyService "AWS ALB" (di dalam E12)
E33. SystemSoftware "PyPI" (di dalam E12)
E34. TechnologyService "AWS EKS" (di dalam E12)
E35. TechnologyService "AWS DynamoDB" (di dalam E12)
E36. TechnologyService "AWS S3" (di dalam E12)
E37. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Hubungan:
R1. Flow dari E13 ke E23
R2. Assignment dari E13 ke E8
R3. Flow dari E23 ke E14
R4. Serving dari E32 ke E23
R5. Assignment dari E17 ke E9
R6. Serving dari E17 ke E13
R7. Flow dari E17 ke E22
R8. Serving dari E25 ke E17
R9. Assignment dari E22 ke E10
R10. Assignment dari E27 ke E19
R11. Serving dari E35 ke E27
R12. Serving dari E18 ke E14
R13. Serving dari E26 ke E18
R14. Serving dari E34 ke E14
R15. Serving dari E16 ke E13
R16. Serving dari E15 ke E13
R17. Assignment dari E15 ke E7
R18. Serving dari E24 ke E15
R19. Serving dari E19 ke E4
R20. Assignment dari E30 ke E6
R21. Serving dari E30 ke E13
R22. Serving dari E31 ke E30
R23. Serving dari E20 ke E5
R24. Assignment dari E28 ke E20
R25. Serving dari E36 ke E28
R26. Assignment dari E21 ke E11
R27. Serving dari E29 ke E21
R28. Serving dari E33 ke E22
R29. Realization dari E9 ke E3
R30. Serving dari E4 ke E3
R31. Serving dari E4 ke E5
R32. Realization dari E7 ke E1
R33. Realization dari E10 ke E3
R34. Realization dari E10 ke E4
R35. Realization dari E8 ke E2
R36. Realization dari E11 ke E5
