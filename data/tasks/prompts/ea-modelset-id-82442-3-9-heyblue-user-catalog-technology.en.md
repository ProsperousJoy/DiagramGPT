Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 32 elements and 27 relationships.
Title: 3.9. HeyBlue User Catalog - Technology

Elements:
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
E14. Node "API Gateway" (inside E13)
E15. Node "AWS Certificate Manager" (inside E13)
E16. Node "AWS Cognito" (inside E13)
E17. CommunicationNetwork "ALB" (inside E13)
E18. TechnologyCollaboration "AWS EKS" (inside E13)
E19. TechnologyService "Fargate Profiles" (inside E13)
E20. TechnologyService "UserCatalog DynamoDB" (inside E13)
E21. Node "UserCatalog Job" (inside E18)
E22. Node "UserCatalog Container" (inside E18)
E23. TechnologyService "AWS Certificate Manager" (inside E13)
E24. TechnologyService "AWS Cognito" (inside E13)
E25. TechnologyService "AWS ALB" (inside E13)
E26. TechnologyService "EKS Control Plane" (inside E13)
E27. Node "UserCatalog DynamoDB" (inside E13)
E28. CommunicationNetwork "outbound network" (inside E13)
E29. TechnologyService "AWS EKS" (inside E13)
E30. TechnologyService "AWS API Gateway" (inside E13)
E31. TechnologyService "AWS DynamoDB" (inside E13)
E32. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Relationships:
R1. Flow from E14 to E17
R2. Assignment from E14 to E9
R3. Flow from E17 to E18
R4. Serving from E25 to E17
R5. Assignment from E22 to E12
R6. Flow from E21 to E28
R7. Serving from E29 to E18
R8. Assignment from E27 to E20
R9. Serving from E19 to E18
R10. Serving from E26 to E19
R11. Serving from E31 to E27
R12. Flow from E28 to E11
R13. Serving from E30 to E14
R14. Serving from E16 to E14
R15. Assignment from E16 to E8
R16. Serving from E24 to E16
R17. Assignment from E15 to E7
R18. Serving from E15 to E14
R19. Serving from E23 to E15
R20. Serving from E20 to E6
R21. Assignment from E11 to E10
R22. Realization from E8 to E2
R23. Realization from E8 to E1
R24. Realization from E8 to E3
R25. Realization from E12 to E6
R26. Realization from E9 to E4
R27. Realization from E10 to E5
