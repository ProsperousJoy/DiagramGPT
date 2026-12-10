Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 5 hubungan.
Judul: Overview - SUP.9 Problem Resolution Management

Elemen:
E1. Outcome "SUP.9.O.1 A problem resolution management strategy is developed"
E2. Outcome "SUP.9.O.2 Problems are recorded, uniquely identified and classified"
E3. Outcome "SUP.9.O.3 Problems are analyzed and assessed to identify an appropriate solution"
E4. Outcome "SUP.9.O.4 Problem resolution is initiated"
E5. Outcome "SUP.9.O.5 Problems are tracked to closure"
E6. Outcome "SUP.9.O.6 The status of problems and their trend are known"
E7. BusinessFunction "SUP.9 Problem Resolution Management"
E8. BusinessObject "08-27 Problem management plan"
E9. Label "This view describes SUP.9 Problem Resolution Management Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E10. BusinessProcess "SUP.9.BP1 Develop a problem resolution management strategy" (di dalam E7)
E11. BusinessObject "13-07 Problem record"
E12. BusinessProcess "SUP.9.BP2 Identify and record the problem" (di dalam E7)
E13. BusinessObject "15-01 Analysis report"
E14. BusinessProcess "SUP.9.BP3 Record the status of problems" (di dalam E7)
E15. BusinessObject "15-05 Evaluation report"
E16. BusinessProcess "SUP.9.BP4 Diagnose the cause and determine the impact of the problem" (di dalam E7)
E17. BusinessObject "15-12 Problem status report"
E18. BusinessProcess "SUP.9.BP5 Authorize urgent resolution action" (di dalam E7)
E19. Label "O. vs. BP. vs. WP. - SUP.9 Problem Resolution Management"
E20. BusinessProcess "SUP.9.BP6 Raise alert notifications" (di dalam E7)
E21. Label "Overview - Process Reference Model"
E22. BusinessProcess "SUP.9.BP7 Initiate problem resolution" (di dalam E7)
E23. BusinessProcess "SUP.9.BP8 Track problems to closure" (di dalam E7)
E24. BusinessProcess "SUP.9.BP9 Analyze problem trends" (di dalam E7)

Hubungan:
R1. Access dengan accessType=Write dari E7 ke E8
R2. Access dengan accessType=Write dari E7 ke E11
R3. Access dengan accessType=Write dari E7 ke E13
R4. Access dengan accessType=Write dari E7 ke E15
R5. Access dengan accessType=Write dari E7 ke E17
