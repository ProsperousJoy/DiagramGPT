Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 16 hubungan.
Judul: O. vs. BP. vs. WP. - SUP.2 Verification

Elemen:
E1. BusinessProcess "SUP.2.BP1 Develop a verification strategy"
E2. BusinessProcess "SUP.2.BP2 Develop criteria for verification"
E3. BusinessProcess "SUP.2.BP3 Conduct verification"
E4. BusinessProcess "SUP.2.BP4 Determine and track actions for verification results"
E5. BusinessProcess "SUP.2.BP5 Report verification results"
E6. Outcome "SUP.2.O.1 A verification strategy is developed, implemented and maintained"
E7. Outcome "SUP.2.O.2 Criteria for verification of all required work products are identified"
E8. Outcome "SUP.2.O.3 Required verification activities are performed"
E9. Outcome "SUP.2.O.4 Defects are identified, recorded and tracked"
E10. Outcome "SUP.2.O.5 Results of the verification activities are made available to the customer and other involved parties"
E11. BusinessObject "13-04 Communication Record"
E12. BusinessObject "13-07 Problem record"
E13. BusinessObject "13-25 Verification results"
E14. BusinessObject "14-02 Corrective Action Register"
E15. BusinessObject "18-07 Quality criteria"
E16. BusinessObject "19-10 Verification strategy"
E17. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and demploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process SUP.2 Verification Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E18. Label "Overview - SUP.2 Verification"
E19. Label "Overview - Process Reference Model"

Hubungan:
R1. Realization dari E11 ke E10
R2. Realization dari E12 ke E8
R3. Realization dari E12 ke E9
R4. Realization dari E12 ke E10
R5. Realization dari E13 ke E7
R6. Realization dari E13 ke E8
R7. Realization dari E13 ke E9
R8. Realization dari E13 ke E10
R9. Realization dari E14 ke E9
R10. Realization dari E15 ke E7
R11. Realization dari E16 ke E6
R12. Realization dari E3 ke E8
R13. Realization dari E2 ke E7
R14. Realization dari E5 ke E10
R15. Realization dari E4 ke E9
R16. Realization dari E1 ke E6
