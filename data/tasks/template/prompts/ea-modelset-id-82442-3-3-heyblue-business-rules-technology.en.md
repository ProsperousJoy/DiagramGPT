Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 37 elements and 36 relationships.
Title: 3.3. HeyBlue Business Rules - Technology

Elements:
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
E13. Node "API Gateway" (inside E12)
E14. TechnologyCollaboration "AWS EKS" (inside E12)
E15. Node "AWS Cognito" (inside E12)
E16. TechnologyService "AWS API Gateway" (inside E12)
E17. Node "Lambda Scoring" (inside E12)
E18. TechnologyService "Fargate Profiles" (inside E12)
E19. TechnologyService "BusinessRules DynamoDB" (inside E12)
E20. TechnologyService "Content Manager S3" (inside E12)
E21. Node "Content Manager CloudFront" (inside E12)
E22. Node "BusinessRules Container" (inside E14)
E23. CommunicationNetwork "ALB" (inside E12)
E24. TechnologyService "AWS Cognito" (inside E12)
E25. TechnologyService "AWS Lambda" (inside E12)
E26. TechnologyService "EKS Control Plane" (inside E12)
E27. Node "BusinessRules DynamoDB" (inside E12)
E28. Node "Content Manager S3" (inside E12)
E29. TechnologyService "AWS CloudFront" (inside E12)
E30. Node "AWS Certificate Manager" (inside E12)
E31. TechnologyService "AWS Certificate Manager" (inside E12)
E32. TechnologyService "AWS ALB" (inside E12)
E33. SystemSoftware "PyPI" (inside E12)
E34. TechnologyService "AWS EKS" (inside E12)
E35. TechnologyService "AWS DynamoDB" (inside E12)
E36. TechnologyService "AWS S3" (inside E12)
E37. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Relationships:
R1. Flow from E13 to E23
R2. Assignment from E13 to E8
R3. Flow from E23 to E14
R4. Serving from E32 to E23
R5. Assignment from E17 to E9
R6. Serving from E17 to E13
R7. Flow from E17 to E22
R8. Serving from E25 to E17
R9. Assignment from E22 to E10
R10. Assignment from E27 to E19
R11. Serving from E35 to E27
R12. Serving from E18 to E14
R13. Serving from E26 to E18
R14. Serving from E34 to E14
R15. Serving from E16 to E13
R16. Serving from E15 to E13
R17. Assignment from E15 to E7
R18. Serving from E24 to E15
R19. Serving from E19 to E4
R20. Assignment from E30 to E6
R21. Serving from E30 to E13
R22. Serving from E31 to E30
R23. Serving from E20 to E5
R24. Assignment from E28 to E20
R25. Serving from E36 to E28
R26. Assignment from E21 to E11
R27. Serving from E29 to E21
R28. Serving from E33 to E22
R29. Realization from E9 to E3
R30. Serving from E4 to E3
R31. Serving from E4 to E5
R32. Realization from E7 to E1
R33. Realization from E10 to E3
R34. Realization from E10 to E4
R35. Realization from E8 to E2
R36. Realization from E11 to E5
