Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 39 elemen dan 38 hubungan.
Judul: 3.4. HeyBlue Content Manager Service - Technology

Elemen:
E1. ApplicationComponent "HeyBlue Content Manager Service"
E2. ApplicationComponent "HeyBlue Store Service" (di dalam E1)
E3. ApplicationComponent "HeyBlue Catalog Service" (di dalam E1)
E4. ApplicationComponent "HeyBlue Content Manager" (di dalam E1)
E5. Artifact "HeyBlue Store Service"
E6. ApplicationComponent "CI/CD engine"
E7. ApplicationComponent "HeyBlue Business Rules"
E8. Node "Prismic SaaS"
E9. SystemSoftware "Prismic"
E10. Artifact "HeyBlue BusinessRules Content Manager"
E11. Artifact "HeyBlue Catalog Service"
E12. Artifact "HeyBlue Lambda Catalog Service"
E13. Artifact "HeyBlue Content Manager CICD"
E14. Artifact "HeyBlue CloudFront"
E15. Node "AWS - us-east-coast-1"
E16. Node "API Gateway" (di dalam E15)
E17. Node "AWS Certificate Manager" (di dalam E15)
E18. Node "AWS Cognito" (di dalam E15)
E19. CommunicationNetwork "ALB" (di dalam E15)
E20. TechnologyCollaboration "AWS EKS" (di dalam E15)
E21. TechnologyService "Catalog Service DynamoDB" (di dalam E15)
E22. Node "Lambda Catalog Service" (di dalam E15)
E23. TechnologyService "Content Manager S3" (di dalam E15)
E24. Node "Content Manager CloudFront" (di dalam E15)
E25. Node "BusinessRules Container" (di dalam E20)
E26. Node "Catalog Service Container" (di dalam E20)
E27. TechnologyService "AWS Certificate Manager" (di dalam E15)
E28. TechnologyService "AWS Cognito" (di dalam E15)
E29. TechnologyService "AWS ALB" (di dalam E15)
E30. Node "Catalog Service DynamoDB" (di dalam E15)
E31. TechnologyService "AWS Lambda" (di dalam E15)
E32. Node "Content Manager S3" (di dalam E15)
E33. TechnologyService "AWS CloudFront" (di dalam E15)
E34. TechnologyService "AWS API Gateway" (di dalam E15)
E35. TechnologyService "AWS Code Pipeline" (di dalam E15)
E36. Node "Content Manager CICD Engine" (di dalam E15)
E37. TechnologyService "AWS DynamoDB" (di dalam E15)
E38. TechnologyService "AWS S3" (di dalam E15)
E39. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Hubungan:
R1. Flow dari E16 ke E19
R2. Serving dari E17 ke E16
R3. Serving dari E27 ke E17
R4. Serving dari E18 ke E16
R5. Serving dari E28 ke E18
R6. Serving dari E34 ke E16
R7. Flow dari E19 ke E20
R8. Serving dari E29 ke E19
R9. Assignment dari E25 ke E10
R10. Assignment dari E26 ke E11
R11. Serving dari E21 ke E3
R12. Assignment dari E30 ke E21
R13. Serving dari E37 ke E30
R14. Assignment dari E22 ke E12
R15. Serving dari E31 ke E22
R16. Assignment dari E32 ke E23
R17. Serving dari E38 ke E32
R18. Serving dari E23 ke E4
R19. Serving dari E23 ke E6
R20. Assignment dari E24 ke E14
R21. Serving dari E33 ke E24
R22. Assignment dari E36 ke E13
R23. Serving dari E35 ke E36
R24. Serving dari E4 ke E3
R25. Serving dari E4 ke E2
R26. Serving dari E3 ke E2
R27. Realization dari E11 ke E3
R28. Realization dari E12 ke E3
R29. Assignment dari E8 ke E5
R30. Assignment dari E8 ke E9
R31. Flow dari E8 ke E16
R32. Realization dari E5 ke E2
R33. Association dari E9 ke E5
R34. Realization dari E14 ke E4
R35. Serving dari E7 ke E3
R36. Serving dari E7 ke E2
R37. Realization dari E10 ke E7
R38. Realization dari E13 ke E6
