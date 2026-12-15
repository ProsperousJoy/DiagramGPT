Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 12 hubungan.
Judul: SDLC High Level Flow

Elemen:
E1. BusinessFunction "Plan"
E2. BusinessFunction "Define Success Criteria"
E3. BusinessFunction "UX/ Design"
E4. BusinessFunction "Build / Test"
E5. BusinessFunction "Intake"
E6. BusinessFunction "Approve Deployment"
E7. BusinessFunction "Deploy"
E8. BusinessFunction "Monitor/Support"
E9. OrJunction "Junction"
E10. OrJunction "Junction"

Hubungan:
R1. Triggering dari E5 ke E1 "Guardrails"
R2. Triggering dari E1 ke E2
R3. Triggering dari E2 ke E3
R4. Triggering dari E3 ke E4
R5. Triggering dari E7 ke E8
R6. Triggering dari E4 ke E9 "Peer Review"
R7. Triggering dari E8 ke E5 "SAFe"
R8. Triggering dari E9 ke E6 "Pass"
R9. Triggering dari E9 ke E4 "Fail"
R10. Triggering dari E10 ke E7 "Yes"
R11. Triggering dari E10 ke E2 "No"
R12. Triggering dari E6 ke E10
