Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 16 hubungan.
Judul: O. vs. BP. vs. WP. - SPL.1 Supplier Tendering

Elemen:
E1. BusinessProcess "SPL.1.BP1 Establish communication interface"
E2. BusinessProcess "SPL.1.BP2 Perform customer inquiry screening"
E3. BusinessProcess "SPL.1.BP3 Establish customer proposal evaluation criteria"
E4. BusinessProcess "SPL.1.BP4 Evaluate customer request for proposal"
E5. BusinessProcess "SPL.1.BP5 Determine need for preliminary pre-studies"
E6. BusinessProcess "SPL.1.BP6 Identify and nominate staff"
E7. BusinessProcess "SPL.1.BP7 Prepare supplier proposal response"
E8. BusinessProcess "SPL.1.BP8 Establish confirmation of agreement"
E9. Outcome "SPL.1.O.1 A communication interface is established and maintained in order torespond to customer inquiries and requests for proposal"
E10. Outcome "SPL.1.O.2 Requests for proposal are evaluated according to defined criteria todetermine whether or not to submit a proposal"
E11. Outcome "SPL.1.O.3 The need to undertake preliminary surveys or feasibility studies isdetermined"
E12. Outcome "SPL.1.O.4 Suitable staff are identified to perform the proposed work"
E13. Outcome "SPL.1.O.5 A supplier proposal is prepared in response to the customer request;and"
E14. Outcome "SPL.1.O.6 Formal confirmation of agreement is obtained"
E15. BusinessObject "02-01 Commitment/agreement"
E16. BusinessObject "08-12 Project Plan"
E17. BusinessObject "12-04 Supplier proposal response"
E18. BusinessObject "13-04 Communication Record"
E19. BusinessObject "13-15 Proposal review record"
E20. BusinessObject "13-19 Review Record"
E21. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and demploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process SPL.1 Supplier Tendering Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E22. Label "Overview - SPL.1 Supplier Tendering"
E23. Label "Overview - Process Reference Model"

Hubungan:
R1. Realization dari E15 ke E14
R2. Realization dari E16 ke E12
R3. Realization dari E17 ke E13
R4. Realization dari E18 ke E14
R5. Realization dari E18 ke E9
R6. Realization dari E19 ke E11
R7. Realization dari E19 ke E12
R8. Realization dari E20 ke E10
R9. Realization dari E3 ke E10
R10. Realization dari E2 ke E9
R11. Realization dari E5 ke E11
R12. Realization dari E4 ke E10
R13. Realization dari E1 ke E9
R14. Realization dari E6 ke E12
R15. Realization dari E7 ke E13
R16. Realization dari E8 ke E14
