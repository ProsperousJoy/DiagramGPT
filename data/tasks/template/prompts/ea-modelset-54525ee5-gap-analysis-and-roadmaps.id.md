Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 21 hubungan.
Judul: Gap analysis and roadmaps

Elemen:
E1. Gap "Gap Baseline - Transition architecture"
E2. Gap "Gap transition architecture - Target architecture"
E3. Plateau "Baseline 2013"
E4. Plateau "Transition architecture2014"
E5. Plateau "Target architecture 2015"
E6. Node "Application server"
E7. ApplicationComponent "CRM system"
E8. BusinessProcess "Register order"
E9. BusinessProcess "Process customer order"
E10. ApplicationInterface "Customer risk interface"
E11. Deliverable "Deployed CRM application"
E12. Deliverable "Deployed hardware"
E13. Deliverable "Revised business processes"
E14. Deliverable "Redeveloped application interfaces"
E15. WorkPackage "Project CRM system"

Hubungan:
R1. Association dari E3 ke E1
R2. Triggering dari E3 ke E4
R3. Triggering dari E4 ke E5
R4. Association dari E4 ke E2
R5. Aggregation dari E4 ke E8
R6. Aggregation dari E5 ke E6
R7. Aggregation dari E5 ke E8
R8. Aggregation dari E5 ke E10
R9. Aggregation dari E5 ke E9
R10. Aggregation dari E5 ke E7
R11. Realization dari E15 ke E14
R12. Realization dari E15 ke E12
R13. Realization dari E15 ke E11
R14. Realization dari E15 ke E13
R15. Realization dari E11 ke E7
R16. Realization dari E14 ke E10
R17. Association dari E1 ke E4
R18. Association dari E2 ke E5
R19. Realization dari E12 ke E6
R20. Realization dari E13 ke E9
R21. Realization dari E13 ke E8
