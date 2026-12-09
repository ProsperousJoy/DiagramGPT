Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 13 hubungan.
Judul: 3.6. HeyBlue QR Interaction - Technology

Elemen:
E1. ApplicationComponent "Identity Manager"
E2. ApplicationComponent "API Gateway"
E3. ApplicationComponent "HeyBlue QR Interaction"
E4. Artifact "HeyBlue Certificate"
E5. Artifact "HeyBlue Cognito"
E6. Artifact "HeyBlue API GW"
E7. Artifact "HeyBlue Lambda QR Interaction"
E8. Node "AWS - us-east-coast-1"
E9. Node "API Gateway" (di dalam E8)
E10. Node "AWS Certificate Manager" (di dalam E8)
E11. Node "AWS Cognito" (di dalam E8)
E12. TechnologyService "AWS API Gateway" (di dalam E8)
E13. Node "Lambda QR" (di dalam E8)
E14. TechnologyService "AWS Certificate Manager" (di dalam E8)
E15. TechnologyService "AWS Cognito" (di dalam E8)
E16. TechnologyService "AWS Lambda" (di dalam E8)
E17. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Hubungan:
R1. Assignment dari E9 ke E6
R2. Serving dari E11 ke E9
R3. Assignment dari E11 ke E5
R4. Assignment dari E10 ke E4
R5. Serving dari E10 ke E9
R6. Serving dari E15 ke E11
R7. Serving dari E14 ke E10
R8. Serving dari E12 ke E9
R9. Assignment dari E13 ke E7
R10. Serving dari E16 ke E13
R11. Realization dari E5 ke E1
R12. Realization dari E6 ke E2
R13. Realization dari E7 ke E3
