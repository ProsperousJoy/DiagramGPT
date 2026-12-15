Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 12 relationships.
Title: SDLC High Level Flow

Elements:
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

Relationships:
R1. Triggering from E5 to E1 "Guardrails"
R2. Triggering from E1 to E2
R3. Triggering from E2 to E3
R4. Triggering from E3 to E4
R5. Triggering from E7 to E8
R6. Triggering from E4 to E9 "Peer Review"
R7. Triggering from E8 to E5 "SAFe"
R8. Triggering from E9 to E6 "Pass"
R9. Triggering from E9 to E4 "Fail"
R10. Triggering from E10 to E7 "Yes"
R11. Triggering from E10 to E2 "No"
R12. Triggering from E6 to E10
