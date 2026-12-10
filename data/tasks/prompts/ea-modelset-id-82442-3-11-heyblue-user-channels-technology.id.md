Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 40 elemen dan 44 hubungan.
Judul: 3.11. HeyBlue User Channels - Technology

Elemen:
E1. ApplicationComponent "HeyBlue BFF Mobile"
E2. ApplicationComponent "HeyBlue Mobile"
E3. ApplicationComponent "HeyBlue Web"
E4. ApplicationComponent "HeyBlue BFF Web"
E5. Artifact "HeyBlue Mobile"
E6. Artifact "AWS SDK"
E7. Artifact "HeyBlue Web"
E8. Artifact "HeyBlue BFF Web"
E9. SystemSoftware "React Native"
E10. Device "Mobile Device"
E11. SystemSoftware "React"
E12. Artifact "HeyBlue BFF Mobile"
E13. SystemSoftware "FastAPI"
E14. Node "AWS - us-east-coast-1"
E15. Node "API Gateway" (di dalam E14)
E16. TechnologyCollaboration "AWS EKS" (di dalam E14)
E17. TechnologyService "Content Manager S3" (di dalam E14)
E18. Node "AWS Certificate Manager" (di dalam E14)
E19. Node "AWS Cognito" (di dalam E14)
E20. Node "AWS Amplify" (di dalam E14)
E21. CommunicationNetwork "ALB" (di dalam E14)
E22. TechnologyService "Catalog Service DynamoDB" (di dalam E14)
E23. Node "Content Manager CloudFront" (di dalam E14)
E24. Node "BFF Mobile Container" (di dalam E16)
E25. Node "BFF Web Container" (di dalam E16)
E26. TechnologyService "AWS Certificate Manager" (di dalam E14)
E27. TechnologyService "AWS Cognito" (di dalam E14)
E28. TechnologyService "AWS Amplify" (di dalam E14)
E29. TechnologyService "AWS ALB" (di dalam E14)
E30. Node "Content Manager CICD Engine" (di dalam E14)
E31. TechnologyService "AWS Code Pipeline" (di dalam E14)
E32. Node "Catalog Service DynamoDB" (di dalam E14)
E33. Node "Content Manager S3" (di dalam E14)
E34. TechnologyService "AWS CloudFront" (di dalam E14)
E35. Node "Lambda Catalog Service" (di dalam E14)
E36. TechnologyService "AWS Lambda" (di dalam E14)
E37. TechnologyService "AWS API Gateway" (di dalam E14)
E38. TechnologyService "AWS DynamoDB" (di dalam E14)
E39. TechnologyService "AWS S3" (di dalam E14)
E40. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Hubungan:
R1. Flow dari E15 ke E21
R2. Serving dari E18 ke E15
R3. Serving dari E26 ke E18
R4. Serving dari E19 ke E15
R5. Serving dari E27 ke E19
R6. Flow dari E21 ke E16
R7. Serving dari E29 ke E21
R8. Assignment dari E24 ke E13
R9. Assignment dari E25 ke E13
R10. Serving dari E22 ke E1
R11. Serving dari E22 ke E4
R12. Assignment dari E32 ke E22
R13. Serving dari E38 ke E32
R14. Serving dari E36 ke E35
R15. Assignment dari E33 ke E17
R16. Serving dari E39 ke E33
R17. Serving dari E17 ke E1
R18. Serving dari E17 ke E4
R19. Serving dari E23 ke E1
R20. Serving dari E23 ke E4
R21. Serving dari E34 ke E23
R22. Serving dari E31 ke E30
R23. Serving dari E20 ke E15
R24. Assignment dari E20 ke E11
R25. Serving dari E28 ke E20
R26. Serving dari E37 ke E15
R27. Serving dari E1 ke E2
R28. Serving dari E4 ke E3
R29. Realization dari E12 ke E1
R30. Realization dari E5 ke E2
R31. Realization dari E5 ke E1
R32. Realization dari E8 ke E4
R33. Realization dari E7 ke E3
R34. Realization dari E6 ke E2
R35. Realization dari E6 ke E3
R36. Realization dari E6 ke E4
R37. Assignment dari E13 ke E12
R38. Assignment dari E13 ke E8
R39. Assignment dari E11 ke E7
R40. Flow dari E10 ke E19
R41. Assignment dari E10 ke E6
R42. Assignment dari E10 ke E5
R43. Assignment dari E10 ke E9
R44. Assignment dari E9 ke E5
