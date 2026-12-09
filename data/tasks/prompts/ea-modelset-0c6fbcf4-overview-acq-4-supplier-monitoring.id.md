Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 9 hubungan.
Judul: Overview - ACQ.4 Supplier Monitoring

Elemen:
E1. Outcome "ACQ.4.O.1 Joint activities, as agreed between the customer and the supplier, areperformed as needed"
E2. Outcome "ACQ.4.O.2 All information, agreed upon for exchange, is communicated regularlybetween the supplier and customer"
E3. Outcome "ACQ.4.O.3 Performance of the supplier is monitored against the agreements"
E4. Outcome "ACQ.4.O.4 Changes to the agreement, if needed, are negotiated between thecustomer and the supplier and documented in the agreement"
E5. BusinessFunction "ACQ.4 Supplier Monitoring"
E6. BusinessObject "02-01 Commitment/agreement"
E7. Label "This view describes ACQ.4 Supplier Monitoring Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E8. BusinessProcess "ACQ.4.BP1 Agree on and maintain joint processes" (di dalam E5)
E9. BusinessObject "13-01 Acceptance record"
E10. BusinessProcess "ACQ.4.BP2 Exchange all agreed information" (di dalam E5)
E11. BusinessObject "13-04 Communication Record"
E12. BusinessProcess "ACQ.4.BP3 Review technical development with the supplier" (di dalam E5)
E13. BusinessObject "13-09 Meeting support record"
E14. BusinessProcess "ACQ.4.BP4: Review progress of the supplier" (di dalam E5)
E15. BusinessObject "13-14 Progress status record"
E16. BusinessProcess "ACQ.4.BP5: Act to correct deviations" (di dalam E5)
E17. Label "O. vs. BP. vs. WP. - ACQ.4 Supplier Monitoring"
E18. BusinessObject "13-16 Change Request"
E19. BusinessObject "13-19 Review Record"
E20. Label "Overview - Process Reference Model"
E21. BusinessObject "14-02 Corrective Action Register"
E22. BusinessObject "15-01 Analysis report"

Hubungan:
R1. Access dengan accessType=Write dari E5 ke E6
R2. Access dengan accessType=Write dari E5 ke E9
R3. Access dengan accessType=Write dari E5 ke E11
R4. Access dengan accessType=Write dari E5 ke E13
R5. Access dengan accessType=Write dari E5 ke E15
R6. Access dengan accessType=Write dari E5 ke E18
R7. Access dengan accessType=Write dari E5 ke E19
R8. Access dengan accessType=Write dari E5 ke E21
R9. Access dengan accessType=Write dari E5 ke E22
