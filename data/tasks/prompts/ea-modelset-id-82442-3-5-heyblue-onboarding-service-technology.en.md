Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 31 elements and 29 relationships.
Title: 3.5. HeyBlue Onboarding Service - Technology

Elements:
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
E15. Node "API Gateway" (inside E14)
E16. Node "AWS Certificate Manager" (inside E14)
E17. Node "AWS Cognito" (inside E14)
E18. TechnologyService "AWS API Gateway" (inside E14)
E19. CommunicationNetwork "ALB" (inside E14)
E20. TechnologyCollaboration "AWS EKS" (inside E14)
E21. CommunicationNetwork "outbound network" (inside E14)
E22. Node "Onboarding Container" (inside E20)
E23. TechnologyService "AWS ALB" (inside E14)
E24. TechnologyService "Fargate Profiles" (inside E14)
E25. TechnologyService "AWS Certificate Manager" (inside E14)
E26. TechnologyService "AWS Cognito" (inside E14)
E27. TechnologyService "Kinesis Data Streams" (inside E14)
E28. Node "Onboarding Kinesis" (inside E14)
E29. TechnologyService "AWS EKS" (inside E14)
E30. TechnologyService "EKS Control Plane" (inside E14)
E31. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Relationships:
R1. Flow from E15 to E19
R2. Assignment from E15 to E10
R3. Flow from E19 to E20
R4. Serving from E23 to E19
R5. Flow from E22 to E17
R6. Assignment from E22 to E11
R7. Flow from E22 to E28
R8. Flow from E22 to E21
R9. Serving from E29 to E20
R10. Serving from E27 to E28
R11. Serving from E18 to E15
R12. Assignment from E17 to E9
R13. Serving from E17 to E15
R14. Serving from E26 to E17
R15. Assignment from E16 to E8
R16. Serving from E16 to E15
R17. Serving from E25 to E16
R18. Flow from E21 to E12
R19. Serving from E24 to E20
R20. Serving from E30 to E24
R21. Realization from E9 to E3
R22. Realization from E9 to E1
R23. Realization from E9 to E2
R24. Assignment from E12 to E6
R25. Assignment from E12 to E13
R26. Realization from E10 to E4
R27. Realization from E11 to E5
R28. Realization from E6 to E7
R29. Association from E13 to E6
