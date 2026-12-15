Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 12 relationships.
Title: New ArchiMate View

Elements:
E1. Label "F-SIR Decoupled Architecture Option"
E2. Label "v0.1.20220210"
E3. Grouping "Dynamics 365"
E4. BusinessEvent "Change To SIN Data Requested"
E5. BusinessFunction "Manual SIN Change (D365)"
E6. ApplicationFunction "SIN Change Workflow <<D365>>"
E7. ApplicationInterface "Change Request Workflow GUI" (inside E6)
E8. DataObject "SIN Support History" (inside E6)
E9. BusinessActor "ESDC Analyst"
E10. BusinessRole "Change Requestor"
E11. BusinessInterface "Change Request Form" (inside E5)
E12. Grouping "SIN CRUD Microservice"
E13. SystemSoftware "ESDC SIN-Reliant System #1"
E14. ApplicationInterface "<<Machine to Machine Interface>> ESDC API"
E15. SystemSoftware "ESDC SIN-Reliant System #20"
E16. TechnologyService "SIN Change Microservice"
E17. SystemSoftware "GC Partner SIN-Reliant System #1"
E18. ApplicationInterface "<<Machine to Machine Interface>> GC API"
E19. SystemSoftware "GC Partner SIN-Reliant System #20"

Relationships:
R1. Serving from E10 to E4
R2. Association from E10 to E9
R3. Association from E10 to E11
R4. Flow from E11 to E7
R5. Flow from E6 to E14
R6. Access with accessType=Write from E7 to E8
R7. Flow from E14 to E16
R8. Flow from E18 to E16
R9. Flow from E13 to E14
R10. Flow from E15 to E14
R11. Flow from E17 to E18
R12. Flow from E19 to E18
