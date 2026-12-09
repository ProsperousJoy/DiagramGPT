Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 10 hubungan.
Judul: O. vs. BP. vs. WP. - ACQ.15 Supplier Qualification

Elemen:
E1. BusinessProcess "ACQ.15.BP1 Establish qualification criteria"
E2. BusinessProcess "ACQ.15.BP2 Evaluate supplier"
E3. BusinessProcess "ACQ.15.BP3 Short-list suppliers with required qualification"
E4. BusinessProcess "ACQ.15.BP4 Evaluate any shortfalls"
E5. BusinessProcess "ACQ.15.BP5 Perform corrective actions"
E6. Outcome "ACQ.15.O.1 Criteria are established for qualifying suppliers"
E7. Outcome "ACQ.15.O.2 Supplier capability determination is performed as necessary"
E8. Outcome "ACQ.15.O.3 The suppliers which possess required qualification are short-listed fortender solution(s) evaluation"
E9. Outcome "ACQ.15.O.4 Any shortfalls in capability are identified and evaluated"
E10. Outcome "ACQ.15.O.5 Any corrective action required by the acquirer is evaluated andperformed"
E11. BusinessObject "14-02 Corrective Action Register"
E12. BusinessObject "14-05 Preferred suppliers register"
E13. BusinessObject "15-16 Improvement opportunity"
E14. BusinessObject "15-21 Supplier evaluation report"
E15. BusinessObject "18-50 Supplier qualification criteria"
E16. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and demploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process ACQ.15 Supplier Qualification Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E17. Label "Overview - ACQ.15 Supplier Qualification"
E18. Label "Overview - Process Reference Model"

Hubungan:
R1. Realization dari E11 ke E10
R2. Realization dari E12 ke E8
R3. Realization dari E13 ke E9
R4. Realization dari E14 ke E7
R5. Realization dari E15 ke E6
R6. Realization dari E1 ke E6
R7. Realization dari E4 ke E9
R8. Realization dari E5 ke E10
R9. Realization dari E2 ke E7
R10. Realization dari E3 ke E8
