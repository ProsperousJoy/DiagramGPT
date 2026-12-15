Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 9 hubungan.
Judul: Overview - MAN.5 Risk Management

Elemen:
E1. Outcome "MAN.5.O.1 The scope of the risk management to be performed is determined"
E2. Outcome "MAN.5.O.2 Appropriate risk management strategies are defined andimplemented"
E3. Outcome "MAN.5.O.3 Risks are identified as they develop during the conduct of the project"
E4. Outcome "MAN.5.O.4 Risks are analyzed and the priority in which to apply resources totreatment of these risks is determined"
E5. Outcome "MAN.5.O.5 Risk measures are defined, applied, and assessed to determinechanges in the status of risk and the progress of the treatment activities"
E6. Outcome "MAN.5.O.6 Appropriate treatment is taken to correct or avoid the impact of riskbased on its priority, probability, and consequence or other definedrisk threshold"
E7. BusinessFunction "MAN.5 Risk Management"
E8. BusinessObject "07-07 Risk measure"
E9. Label "This view describes MAN.5 Risk Management Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E10. BusinessProcess "MAN.5.BP1 Establish risk management scope" (di dalam E7)
E11. BusinessObject "08-14 Recovery plan"
E12. BusinessProcess "MAN.5.BP2 Define risk management strategies" (di dalam E7)
E13. BusinessObject "08-19 Risk management plan"
E14. BusinessProcess "MAN.5.BP3 Identify risks" (di dalam E7)
E15. BusinessObject "08-20 Risk mitigation plan"
E16. BusinessProcess "MAN.5.BP4 Analyze risks" (di dalam E7)
E17. BusinessObject "13-20 Risk action request"
E18. BusinessProcess "MAN.5.BP5 Define risk treatment actions" (di dalam E7)
E19. BusinessObject "14-02 Corrective Action Register"
E20. Label "O. vs. BP. vs. WP. - MAN.5 Risk Management"
E21. BusinessProcess "MAN.5.BP6: Monitor risks" (di dalam E7)
E22. BusinessObject "14-08 Tracking system"
E23. Label "Overview - Process Reference Model"
E24. BusinessProcess "MAN.5.BP7: Take corrective action" (di dalam E7)
E25. BusinessObject "15-08 Risk analysis report"
E26. BusinessObject "15-09 Risk status report"

Hubungan:
R1. Access dengan accessType=Write dari E7 ke E8
R2. Access dengan accessType=Write dari E7 ke E11
R3. Access dengan accessType=Write dari E7 ke E13
R4. Access dengan accessType=Write dari E7 ke E15
R5. Access dengan accessType=Write dari E7 ke E17
R6. Access dengan accessType=Write dari E7 ke E19
R7. Access dengan accessType=Write dari E7 ke E22
R8. Access dengan accessType=Write dari E7 ke E25
R9. Access dengan accessType=Write dari E7 ke E26
