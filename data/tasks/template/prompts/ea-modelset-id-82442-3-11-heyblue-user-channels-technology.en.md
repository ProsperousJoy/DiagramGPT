Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 40 elements and 44 relationships.
Title: 3.11. HeyBlue User Channels - Technology

Elements:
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
E15. Node "API Gateway" (inside E14)
E16. TechnologyCollaboration "AWS EKS" (inside E14)
E17. TechnologyService "Content Manager S3" (inside E14)
E18. Node "AWS Certificate Manager" (inside E14)
E19. Node "AWS Cognito" (inside E14)
E20. Node "AWS Amplify" (inside E14)
E21. CommunicationNetwork "ALB" (inside E14)
E22. TechnologyService "Catalog Service DynamoDB" (inside E14)
E23. Node "Content Manager CloudFront" (inside E14)
E24. Node "BFF Mobile Container" (inside E16)
E25. Node "BFF Web Container" (inside E16)
E26. TechnologyService "AWS Certificate Manager" (inside E14)
E27. TechnologyService "AWS Cognito" (inside E14)
E28. TechnologyService "AWS Amplify" (inside E14)
E29. TechnologyService "AWS ALB" (inside E14)
E30. Node "Content Manager CICD Engine" (inside E14)
E31. TechnologyService "AWS Code Pipeline" (inside E14)
E32. Node "Catalog Service DynamoDB" (inside E14)
E33. Node "Content Manager S3" (inside E14)
E34. TechnologyService "AWS CloudFront" (inside E14)
E35. Node "Lambda Catalog Service" (inside E14)
E36. TechnologyService "AWS Lambda" (inside E14)
E37. TechnologyService "AWS API Gateway" (inside E14)
E38. TechnologyService "AWS DynamoDB" (inside E14)
E39. TechnologyService "AWS S3" (inside E14)
E40. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Relationships:
R1. Flow from E15 to E21
R2. Serving from E18 to E15
R3. Serving from E26 to E18
R4. Serving from E19 to E15
R5. Serving from E27 to E19
R6. Flow from E21 to E16
R7. Serving from E29 to E21
R8. Assignment from E24 to E13
R9. Assignment from E25 to E13
R10. Serving from E22 to E1
R11. Serving from E22 to E4
R12. Assignment from E32 to E22
R13. Serving from E38 to E32
R14. Serving from E36 to E35
R15. Assignment from E33 to E17
R16. Serving from E39 to E33
R17. Serving from E17 to E1
R18. Serving from E17 to E4
R19. Serving from E23 to E1
R20. Serving from E23 to E4
R21. Serving from E34 to E23
R22. Serving from E31 to E30
R23. Serving from E20 to E15
R24. Assignment from E20 to E11
R25. Serving from E28 to E20
R26. Serving from E37 to E15
R27. Serving from E1 to E2
R28. Serving from E4 to E3
R29. Realization from E12 to E1
R30. Realization from E5 to E2
R31. Realization from E5 to E1
R32. Realization from E8 to E4
R33. Realization from E7 to E3
R34. Realization from E6 to E2
R35. Realization from E6 to E3
R36. Realization from E6 to E4
R37. Assignment from E13 to E12
R38. Assignment from E13 to E8
R39. Assignment from E11 to E7
R40. Flow from E10 to E19
R41. Assignment from E10 to E6
R42. Assignment from E10 to E5
R43. Assignment from E10 to E9
R44. Assignment from E9 to E5
