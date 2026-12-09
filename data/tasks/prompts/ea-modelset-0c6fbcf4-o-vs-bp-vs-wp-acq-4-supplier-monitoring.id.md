Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 23 hubungan.
Judul: O. vs. BP. vs. WP. - ACQ.4 Supplier Monitoring

Elemen:
E1. BusinessProcess "ACQ.4.BP1 Agree on and maintain joint processes"
E2. BusinessProcess "ACQ.4.BP2 Exchange all agreed information"
E3. BusinessProcess "ACQ.4.BP3 Review technical development with the supplier"
E4. BusinessProcess "ACQ.4.BP4: Review progress of the supplier"
E5. BusinessProcess "ACQ.4.BP5: Act to correct deviations"
E6. Outcome "ACQ.4.O.1 Joint activities, as agreed between the customer and the supplier, areperformed as needed"
E7. Outcome "ACQ.4.O.2 All information, agreed upon for exchange, is communicated regularlybetween the supplier and customer"
E8. Outcome "ACQ.4.O.3 Performance of the supplier is monitored against the agreements"
E9. Outcome "ACQ.4.O.4 Changes to the agreement, if needed, are negotiated between thecustomer and the supplier and documented in the agreement"
E10. BusinessObject "02-01 Commitment/agreement"
E11. BusinessObject "13-01 Acceptance record"
E12. BusinessObject "13-04 Communication Record"
E13. BusinessObject "13-09 Meeting support record"
E14. BusinessObject "13-14 Progress status record"
E15. BusinessObject "13-16 Change Request"
E16. BusinessObject "13-19 Review Record"
E17. BusinessObject "14-02 Corrective Action Register"
E18. BusinessObject "15-01 Analysis report"
E19. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and demploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process ACQ.4 Supplier Monitoring Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E20. Label "Overview - ACQ.4 Supplier Monitoring"
E21. Label "Overview - Process Reference Model"

Hubungan:
R1. Realization dari E11 ke E8
R2. Realization dari E10 ke E9
R3. Realization dari E12 ke E6
R4. Realization dari E12 ke E7
R5. Realization dari E13 ke E6
R6. Realization dari E14 ke E7
R7. Realization dari E15 ke E9
R8. Realization dari E16 ke E7
R9. Realization dari E17 ke E9
R10. Realization dari E2 ke E6
R11. Realization dari E2 ke E7
R12. Realization dari E2 ke E8
R13. Realization dari E1 ke E6
R14. Realization dari E1 ke E7
R15. Realization dari E1 ke E9
R16. Realization dari E4 ke E6
R17. Realization dari E4 ke E8
R18. Realization dari E4 ke E9
R19. Realization dari E3 ke E6
R20. Realization dari E3 ke E8
R21. Realization dari E3 ke E9
R22. Realization dari E5 ke E9
R23. Realization dari E18 ke E8
