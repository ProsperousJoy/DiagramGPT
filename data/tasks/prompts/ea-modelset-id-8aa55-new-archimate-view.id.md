Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 12 hubungan.
Judul: New ArchiMate View

Elemen:
E1. Label "F-SIR Decoupled Architecture Option"
E2. Label "v0.1.20220210"
E3. Grouping "Dynamics 365"
E4. BusinessEvent "Change To SIN Data Requested"
E5. BusinessFunction "Manual SIN Change (D365)"
E6. ApplicationFunction "SIN Change Workflow <<D365>>"
E7. ApplicationInterface "Change Request Workflow GUI" (di dalam E6)
E8. DataObject "SIN Support History" (di dalam E6)
E9. BusinessActor "ESDC Analyst"
E10. BusinessRole "Change Requestor"
E11. BusinessInterface "Change Request Form" (di dalam E5)
E12. Grouping "SIN CRUD Microservice"
E13. SystemSoftware "ESDC SIN-Reliant System #1"
E14. ApplicationInterface "<<Machine to Machine Interface>> ESDC API"
E15. SystemSoftware "ESDC SIN-Reliant System #20"
E16. TechnologyService "SIN Change Microservice"
E17. SystemSoftware "GC Partner SIN-Reliant System #1"
E18. ApplicationInterface "<<Machine to Machine Interface>> GC API"
E19. SystemSoftware "GC Partner SIN-Reliant System #20"

Hubungan:
R1. Serving dari E10 ke E4
R2. Association dari E10 ke E9
R3. Association dari E10 ke E11
R4. Flow dari E11 ke E7
R5. Flow dari E6 ke E14
R6. Access dengan accessType=Write dari E7 ke E8
R7. Flow dari E14 ke E16
R8. Flow dari E18 ke E16
R9. Flow dari E13 ke E14
R10. Flow dari E15 ke E14
R11. Flow dari E17 ke E18
R12. Flow dari E19 ke E18
