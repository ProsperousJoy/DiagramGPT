Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 14 hubungan.
Judul: O. vs. BP. vs. WP. - ACQ.3 Contract Agreement

Elemen:
E1. BusinessProcess "ACQ.3.BP1 Negotiate the contract/agreement"
E2. BusinessProcess "ACQ.3.BP2 Specify rights and duties"
E3. BusinessProcess "ACQ.3.BP3 Review contract/agreement for supplier capability monitoring"
E4. BusinessProcess "ACQ.3.BP4: Review contract/agreement for risk mitigation actions"
E5. BusinessProcess "ACQ.3.BP5: Approve contract/agreement"
E6. BusinessProcess "ACQ.3.BP6 Award contract/agreement"
E7. BusinessProcess "ACQ.3.BP7 Communicate result to tenderers"
E8. Outcome "ACQ.3.O.1 A contract/agreement is negotiated, reviewed, approved and awardedto the supplier(s)"
E9. Outcome "ACQ.3.O.2 The contract/agreement clearly and unambiguously specifies theexpectations, responsibilities, work products/deliverables and liabilitiesof both the supplier(s) and the acquirer"
E10. Outcome "ACQ.3.O.3 Mechanisms for monitoring the capability and performance of thesupplier(s) and for mitigation of identified risks are reviewed andconsidered for inclusion in the contract conditions"
E11. Outcome "ACQ.3.O.4 Proposers/tenderers are notified of the result of proposal/tenderselection"
E12. BusinessObject "02-00 Contract"
E13. BusinessObject "02-01 Commitment/agreement"
E14. BusinessObject "13-04 Communication Record"
E15. BusinessObject "13-05 Contract review record"
E16. BusinessObject "13-09 Meeting support record"
E17. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and demploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process ACQ.3 Contract Agreement Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E18. Label "Overview - ACQ.3 Contract Agreement"
E19. Label "Overview - Process Reference Model"

Hubungan:
R1. Realization dari E12 ke E8
R2. Realization dari E12 ke E9
R3. Realization dari E12 ke E10
R4. Realization dari E13 ke E8
R5. Realization dari E14 ke E11
R6. Realization dari E15 ke E8
R7. Realization dari E16 ke E8
R8. Realization dari E1 ke E8
R9. Realization dari E2 ke E9
R10. Realization dari E4 ke E10
R11. Realization dari E5 ke E8
R12. Realization dari E3 ke E10
R13. Realization dari E7 ke E11
R14. Realization dari E6 ke E8
