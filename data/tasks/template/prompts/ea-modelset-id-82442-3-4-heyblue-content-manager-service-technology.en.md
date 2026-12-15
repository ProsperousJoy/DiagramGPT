Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 39 elements and 38 relationships.
Title: 3.4. HeyBlue Content Manager Service - Technology

Elements:
E1. ApplicationComponent "HeyBlue Content Manager Service"
E2. ApplicationComponent "HeyBlue Store Service" (inside E1)
E3. ApplicationComponent "HeyBlue Catalog Service" (inside E1)
E4. ApplicationComponent "HeyBlue Content Manager" (inside E1)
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
E16. Node "API Gateway" (inside E15)
E17. Node "AWS Certificate Manager" (inside E15)
E18. Node "AWS Cognito" (inside E15)
E19. CommunicationNetwork "ALB" (inside E15)
E20. TechnologyCollaboration "AWS EKS" (inside E15)
E21. TechnologyService "Catalog Service DynamoDB" (inside E15)
E22. Node "Lambda Catalog Service" (inside E15)
E23. TechnologyService "Content Manager S3" (inside E15)
E24. Node "Content Manager CloudFront" (inside E15)
E25. Node "BusinessRules Container" (inside E20)
E26. Node "Catalog Service Container" (inside E20)
E27. TechnologyService "AWS Certificate Manager" (inside E15)
E28. TechnologyService "AWS Cognito" (inside E15)
E29. TechnologyService "AWS ALB" (inside E15)
E30. Node "Catalog Service DynamoDB" (inside E15)
E31. TechnologyService "AWS Lambda" (inside E15)
E32. Node "Content Manager S3" (inside E15)
E33. TechnologyService "AWS CloudFront" (inside E15)
E34. TechnologyService "AWS API Gateway" (inside E15)
E35. TechnologyService "AWS Code Pipeline" (inside E15)
E36. Node "Content Manager CICD Engine" (inside E15)
E37. TechnologyService "AWS DynamoDB" (inside E15)
E38. TechnologyService "AWS S3" (inside E15)
E39. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Relationships:
R1. Flow from E16 to E19
R2. Serving from E17 to E16
R3. Serving from E27 to E17
R4. Serving from E18 to E16
R5. Serving from E28 to E18
R6. Serving from E34 to E16
R7. Flow from E19 to E20
R8. Serving from E29 to E19
R9. Assignment from E25 to E10
R10. Assignment from E26 to E11
R11. Serving from E21 to E3
R12. Assignment from E30 to E21
R13. Serving from E37 to E30
R14. Assignment from E22 to E12
R15. Serving from E31 to E22
R16. Assignment from E32 to E23
R17. Serving from E38 to E32
R18. Serving from E23 to E4
R19. Serving from E23 to E6
R20. Assignment from E24 to E14
R21. Serving from E33 to E24
R22. Assignment from E36 to E13
R23. Serving from E35 to E36
R24. Serving from E4 to E3
R25. Serving from E4 to E2
R26. Serving from E3 to E2
R27. Realization from E11 to E3
R28. Realization from E12 to E3
R29. Assignment from E8 to E5
R30. Assignment from E8 to E9
R31. Flow from E8 to E16
R32. Realization from E5 to E2
R33. Association from E9 to E5
R34. Realization from E14 to E4
R35. Serving from E7 to E3
R36. Serving from E7 to E2
R37. Realization from E10 to E7
R38. Realization from E13 to E6
