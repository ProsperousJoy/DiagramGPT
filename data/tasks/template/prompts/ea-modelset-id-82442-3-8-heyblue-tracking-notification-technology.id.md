Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 28 hubungan.
Judul: 3.8. HeyBlue Tracking & Notification - Technology

Elemen:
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
E14. Node "API Gateway" (di dalam E13)
E15. Node "Lambda Tracking & Notification" (di dalam E13)
E16. Node "AWS EventBridge" (di dalam E13)
E17. Node "AWS Location Service" (di dalam E13)
E18. Node "AWS AppSync" (di dalam E13)
E19. Node "AWS SNS" (di dalam E13)
E20. Node "AWS Cognito" (di dalam E13)
E21. TechnologyService "AWS Lambda" (di dalam E13)
E22. TechnologyService "AWS EventBridge" (di dalam E13)
E23. TechnologyService "AWS Location Service" (di dalam E13)
E24. TechnologyService "AWS AppSync" (di dalam E13)
E25. TechnologyService "AWS SNS" (di dalam E13)
E26. TechnologyService "AWS Cognito" (di dalam E13)
E27. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Hubungan:
R1. Assignment dari E15 ke E8
R2. Serving dari E21 ke E15
R3. Serving dari E20 ke E14
R4. Assignment dari E20 ke E12
R5. Serving dari E26 ke E20
R6. Assignment dari E18 ke E11
R7. Serving dari E24 ke E18
R8. Flow dari E17 ke E16
R9. Assignment dari E17 ke E10
R10. Serving dari E23 ke E17
R11. Assignment dari E16 ke E9
R12. Serving dari E22 ke E16
R13. Serving dari E25 ke E19
R14. Realization dari E8 ke E4
R15. Serving dari E4 ke E1
R16. Serving dari E5 ke E1
R17. Realization dari E2 ke E1
R18. Association dari E2 ke E6
R19. Assignment dari E3 ke E2
R20. Flow dari E3 ke E20
R21. Flow dari E3 ke E19
R22. Assignment dari E3 ke E6
R23. Realization dari E12 ke E7
R24. Realization dari E9 ke E4
R25. Realization dari E10 ke E4
R26. Realization dari E11 ke E4
R27. Realization dari E6 ke E1
R28. Realization dari E6 ke E5
