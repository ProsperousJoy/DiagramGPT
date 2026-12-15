Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 13 relationships.
Title: 3.6. HeyBlue QR Interaction - Technology

Elements:
E1. ApplicationComponent "Identity Manager"
E2. ApplicationComponent "API Gateway"
E3. ApplicationComponent "HeyBlue QR Interaction"
E4. Artifact "HeyBlue Certificate"
E5. Artifact "HeyBlue Cognito"
E6. Artifact "HeyBlue API GW"
E7. Artifact "HeyBlue Lambda QR Interaction"
E8. Node "AWS - us-east-coast-1"
E9. Node "API Gateway" (inside E8)
E10. Node "AWS Certificate Manager" (inside E8)
E11. Node "AWS Cognito" (inside E8)
E12. TechnologyService "AWS API Gateway" (inside E8)
E13. Node "Lambda QR" (inside E8)
E14. TechnologyService "AWS Certificate Manager" (inside E8)
E15. TechnologyService "AWS Cognito" (inside E8)
E16. TechnologyService "AWS Lambda" (inside E8)
E17. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Relationships:
R1. Assignment from E9 to E6
R2. Serving from E11 to E9
R3. Assignment from E11 to E5
R4. Assignment from E10 to E4
R5. Serving from E10 to E9
R6. Serving from E15 to E11
R7. Serving from E14 to E10
R8. Serving from E12 to E9
R9. Assignment from E13 to E7
R10. Serving from E16 to E13
R11. Realization from E5 to E1
R12. Realization from E6 to E2
R13. Realization from E7 to E3
