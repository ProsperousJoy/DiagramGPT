Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 6 hubungan.
Judul: Overview - SPL.1 Supplier Tendering

Elemen:
E1. Outcome "SPL.1.O.1 A communication interface is established and maintained in order torespond to customer inquiries and requests for proposal"
E2. Outcome "SPL.1.O.2 Requests for proposal are evaluated according to defined criteria todetermine whether or not to submit a proposal"
E3. Outcome "SPL.1.O.3 The need to undertake preliminary surveys or feasibility studies isdetermined"
E4. Outcome "SPL.1.O.4 Suitable staff are identified to perform the proposed work"
E5. Outcome "SPL.1.O.5 A supplier proposal is prepared in response to the customer request;and"
E6. Outcome "SPL.1.O.6 Formal confirmation of agreement is obtained"
E7. BusinessFunction "SPL.1 Supplier Tendering"
E8. BusinessObject "02-01 Commitment/agreement"
E9. Label "This view describes SPL.1 Supplier Tendering Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E10. BusinessProcess "SPL.1.BP1 Establish communication interface" (di dalam E7)
E11. BusinessObject "08-12 Project Plan"
E12. BusinessProcess "SPL.1.BP2 Perform customer inquiry screening" (di dalam E7)
E13. BusinessObject "12-04 Supplier proposal response"
E14. BusinessProcess "SPL.1.BP3 Establish customer proposal evaluation criteria" (di dalam E7)
E15. BusinessObject "13-04 Communication Record"
E16. BusinessProcess "SPL.1.BP4 Evaluate customer request for proposal" (di dalam E7)
E17. BusinessProcess "SPL.1.BP5 Determine need for preliminary pre-studies" (di dalam E7)
E18. BusinessObject "13-15 Proposal review record"
E19. Label "O. vs. BP. vs. WP. - SPL.1 Supplier Tendering"
E20. BusinessProcess "SPL.1.BP6 Identify and nominate staff" (di dalam E7)
E21. Label "Overview - Process Reference Model"
E22. BusinessObject "13-19 Review Record"
E23. BusinessProcess "SPL.1.BP7 Prepare supplier proposal response" (di dalam E7)
E24. BusinessProcess "SPL.1.BP8 Establish confirmation of agreement" (di dalam E7)

Hubungan:
R1. Access dengan accessType=Write dari E7 ke E8
R2. Access dengan accessType=Write dari E7 ke E11
R3. Access dengan accessType=Write dari E7 ke E13
R4. Access dengan accessType=Write dari E7 ke E15
R5. Access dengan accessType=Write dari E7 ke E18
R6. Access dengan accessType=Write dari E7 ke E22
