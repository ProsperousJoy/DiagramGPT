Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 25 relationships.
Title: 3.10. HeyBlue User Service - Technology

Elements:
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
E11. Node "API Gateway" (inside E10)
E12. TechnologyCollaboration "AWS EKS" (inside E10)
E13. Node "AWS Certificate Manager" (inside E10)
E14. Node "AWS Cognito" (inside E10)
E15. CommunicationNetwork "ALB" (inside E10)
E16. TechnologyService "Fargate Profiles" (inside E10)
E17. TechnologyService "User Service AuroraDB" (inside E10)
E18. Node "User Service Container" (inside E12)
E19. TechnologyService "AWS Certificate Manager" (inside E10)
E20. TechnologyService "AWS Cognito" (inside E10)
E21. TechnologyService "AWS ALB" (inside E10)
E22. Node "User Service Kinesis" (inside E10)
E23. TechnologyService "EKS Control Plane" (inside E10)
E24. Node "UserDomain Aurora" (inside E10)
E25. TechnologyService "AWS API Gateway" (inside E10)
E26. TechnologyService "Kinesis Data Streams" (inside E10)
E27. TechnologyService "AWS EKS" (inside E10)
E28. TechnologyService "AWS Aurora" (inside E10)
E29. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Relationships:
R1. Assignment from E18 to E8
R2. Flow from E18 to E22
R3. Serving from E27 to E12
R4. Flow from E11 to E15
R5. Assignment from E11 to E9
R6. Serving from E25 to E11
R7. Serving from E19 to E13
R8. Flow from E15 to E12
R9. Serving from E21 to E15
R10. Serving from E26 to E22
R11. Assignment from E24 to E17
R12. Serving from E28 to E24
R13. Serving from E16 to E12
R14. Serving from E14 to E11
R15. Assignment from E14 to E7
R16. Serving from E20 to E14
R17. Assignment from E13 to E6
R18. Serving from E13 to E11
R19. Serving from E17 to E4
R20. Serving from E23 to E16
R21. Realization from E9 to E5
R22. Realization from E7 to E3
R23. Realization from E7 to E2
R24. Realization from E7 to E1
R25. Realization from E8 to E4
