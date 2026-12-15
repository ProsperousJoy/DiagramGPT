Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 32 elements and 30 relationships.
Title: 3.7. HeyBlue Scoring - Technology

Elements:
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
E12. Node "API Gateway" (inside E11)
E13. TechnologyCollaboration "AWS EKS" (inside E11)
E14. Node "AWS Certificate Manager" (inside E11)
E15. Node "AWS Cognito" (inside E11)
E16. TechnologyService "Scoring DynamoDB" (inside E11)
E17. Node "Lambda Scoring" (inside E11)
E18. Node "BusinessRules Container" (inside E13)
E19. Node "Scoring Kinesis" (inside E11)
E20. CommunicationNetwork "ALB" (inside E11)
E21. TechnologyService "AWS Certificate Manager" (inside E11)
E22. TechnologyService "AWS Cognito" (inside E11)
E23. Node "Scoring DynamoDB" (inside E11)
E24. TechnologyService "AWS Lambda" (inside E11)
E25. TechnologyService "Fargate Profiles" (inside E11)
E26. TechnologyService "AWS EKS" (inside E11)
E27. TechnologyService "AWS ALB" (inside E11)
E28. TechnologyService "AWS API Gateway" (inside E11)
E29. TechnologyService "AWS DynamoDB" (inside E11)
E30. TechnologyService "EKS Control Plane" (inside E11)
E31. TechnologyService "Kinesis Data Streams" (inside E11)
E32. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Relationships:
R1. Flow from E12 to E20
R2. Assignment from E12 to E10
R3. Serving from E28 to E12
R4. Assignment from E18 to E9
R5. Flow from E18 to E19
R6. Serving from E15 to E12
R7. Assignment from E15 to E7
R8. Serving from E22 to E15
R9. Assignment from E14 to E6
R10. Serving from E14 to E12
R11. Serving from E21 to E14
R12. Serving from E17 to E12
R13. Assignment from E17 to E8
R14. Flow from E17 to E18
R15. Serving from E24 to E17
R16. Serving from E26 to E13
R17. Serving from E25 to E13
R18. Serving from E30 to E25
R19. Serving from E31 to E19
R20. Assignment from E23 to E16
R21. Serving from E29 to E23
R22. Serving from E16 to E4
R23. Flow from E20 to E13
R24. Serving from E27 to E20
R25. Realization from E7 to E3
R26. Realization from E7 to E1
R27. Realization from E7 to E2
R28. Realization from E8 to E4
R29. Realization from E9 to E4
R30. Realization from E10 to E5
