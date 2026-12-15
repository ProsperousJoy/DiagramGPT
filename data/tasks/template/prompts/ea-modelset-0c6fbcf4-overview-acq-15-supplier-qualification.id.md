Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 5 hubungan.
Judul: Overview - ACQ.15 Supplier Qualification

Elemen:
E1. Outcome "ACQ.15.O.1 Criteria are established for qualifying suppliers"
E2. Outcome "ACQ.15.O.2 Supplier capability determination is performed as necessary"
E3. Outcome "ACQ.15.O.3 The suppliers which possess required qualification are short-listed fortender solution(s) evaluation"
E4. Outcome "ACQ.15.O.4 Any shortfalls in capability are identified and evaluated"
E5. Outcome "ACQ.15.O.5 Any corrective action required by the acquirer is evaluated andperformed"
E6. BusinessFunction "ACQ.15 Supplier Qualification"
E7. BusinessObject "14-02 Corrective Action Register"
E8. Label "This view describes Overview - ACQ.15 Supplier Qualification Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E9. BusinessProcess "ACQ.15.BP1 Establish qualification criteria" (di dalam E6)
E10. BusinessObject "14-05 Preferred suppliers register"
E11. BusinessProcess "ACQ.15.BP2 Evaluate supplier" (di dalam E6)
E12. BusinessObject "15-16 Improvement opportunity"
E13. BusinessProcess "ACQ.15.BP3 Short-list suppliers with required qualification" (di dalam E6)
E14. BusinessProcess "ACQ.15.BP4 Evaluate any shortfalls" (di dalam E6)
E15. BusinessObject "15-21 Supplier evaluation report"
E16. BusinessProcess "ACQ.15.BP5 Perform corrective actions" (di dalam E6)
E17. Label "O. vs. BP. vs. WP. - ACQ.15 Supplier Qualification"
E18. BusinessObject "18-50 Supplier qualification criteria"
E19. Label "Overview - Process Reference Model"

Hubungan:
R1. Access dengan accessType=Write dari E6 ke E7
R2. Access dengan accessType=Write dari E6 ke E10
R3. Access dengan accessType=Write dari E6 ke E12
R4. Access dengan accessType=Write dari E6 ke E15
R5. Access dengan accessType=Write dari E6 ke E18
