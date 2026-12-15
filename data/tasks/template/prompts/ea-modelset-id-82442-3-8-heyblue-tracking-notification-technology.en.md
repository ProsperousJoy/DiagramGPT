Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 28 relationships.
Title: 3.8. HeyBlue Tracking & Notification - Technology

Elements:
E1. ApplicationComponent "HeyBlue Mobile"
E2. Artifact "AWS SDK"
E3. Device "Mobile Device"
E4. ApplicationComponent "HeyBlue Tracking & Notification"
E5. ApplicationComponent "HeyBlue BFF Mobile"
E6. Artifact "HeyBlue Mobile"
E7. ApplicationComponent "Identity Manager"
E8. Artifact "HeyBlue Lambda Tracking & Notification"
E9. Artifact "HeyBlue EventBridge"
E10. Artifact "HeyBlue LocationService"
E11. Artifact "HeyBlue AppSync"
E12. Artifact "HeyBlue Cognito"
E13. Node "AWS - us-east-coast-1"
E14. Node "API Gateway" (inside E13)
E15. Node "Lambda Tracking & Notification" (inside E13)
E16. Node "AWS EventBridge" (inside E13)
E17. Node "AWS Location Service" (inside E13)
E18. Node "AWS AppSync" (inside E13)
E19. Node "AWS SNS" (inside E13)
E20. Node "AWS Cognito" (inside E13)
E21. TechnologyService "AWS Lambda" (inside E13)
E22. TechnologyService "AWS EventBridge" (inside E13)
E23. TechnologyService "AWS Location Service" (inside E13)
E24. TechnologyService "AWS AppSync" (inside E13)
E25. TechnologyService "AWS SNS" (inside E13)
E26. TechnologyService "AWS Cognito" (inside E13)
E27. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Relationships:
R1. Assignment from E15 to E8
R2. Serving from E21 to E15
R3. Serving from E20 to E14
R4. Assignment from E20 to E12
R5. Serving from E26 to E20
R6. Assignment from E18 to E11
R7. Serving from E24 to E18
R8. Flow from E17 to E16
R9. Assignment from E17 to E10
R10. Serving from E23 to E17
R11. Assignment from E16 to E9
R12. Serving from E22 to E16
R13. Serving from E25 to E19
R14. Realization from E8 to E4
R15. Serving from E4 to E1
R16. Serving from E5 to E1
R17. Realization from E2 to E1
R18. Association from E2 to E6
R19. Assignment from E3 to E2
R20. Flow from E3 to E20
R21. Flow from E3 to E19
R22. Assignment from E3 to E6
R23. Realization from E12 to E7
R24. Realization from E9 to E4
R25. Realization from E10 to E4
R26. Realization from E11 to E4
R27. Realization from E6 to E1
R28. Realization from E6 to E5
