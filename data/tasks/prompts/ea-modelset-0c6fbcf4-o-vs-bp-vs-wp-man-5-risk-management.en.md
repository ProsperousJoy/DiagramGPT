Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 31 relationships.
Title: O. vs. BP. vs. WP. - MAN.5 Risk Management

Elements:
E1. BusinessProcess "MAN.5.BP1 Establish risk management scope"
E2. BusinessProcess "MAN.5.BP2 Define risk management strategies"
E3. BusinessProcess "MAN.5.BP3 Identify risks"
E4. BusinessProcess "MAN.5.BP4 Analyze risks"
E5. BusinessProcess "MAN.5.BP5 Define risk treatment actions"
E6. BusinessProcess "MAN.5.BP6: Monitor risks"
E7. BusinessProcess "MAN.5.BP7: Take corrective action"
E8. Outcome "MAN.5.O.1 The scope of the risk management to be performed is determined"
E9. Outcome "MAN.5.O.2 Appropriate risk management strategies are defined andimplemented"
E10. Outcome "MAN.5.O.3 Risks are identified as they develop during the conduct of the project"
E11. Outcome "MAN.5.O.4 Risks are analyzed and the priority in which to apply resources totreatment of these risks is determined"
E12. Outcome "MAN.5.O.5 Risk measures are defined, applied, and assessed to determinechanges in the status of risk and the progress of the treatment activities"
E13. Outcome "MAN.5.O.6 Appropriate treatment is taken to correct or avoid the impact of riskbased on its priority, probability, and consequence or other definedrisk threshold"
E14. BusinessObject "07-07 Risk measure"
E15. BusinessObject "08-14 Recovery plan"
E16. BusinessObject "08-19 Risk management plan"
E17. BusinessObject "08-20 Risk mitigation plan"
E18. BusinessObject "13-20 Risk action request"
E19. BusinessObject "14-02 Corrective Action Register"
E20. BusinessObject "14-08 Tracking system"
E21. BusinessObject "15-08 Risk analysis report"
E22. BusinessObject "15-09 Risk status report"
E23. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and demploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process MAN.5 Risk Management Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E24. Label "Overview - MAN.5 Risk Management"
E25. Label "Overview - Process Reference Model"

Relationships:
R1. Realization from E1 to E8
R2. Realization from E2 to E9
R3. Realization from E14 to E12
R4. Realization from E15 to E11
R5. Realization from E15 to E13
R6. Realization from E16 to E8
R7. Realization from E16 to E9
R8. Realization from E16 to E10
R9. Realization from E16 to E11
R10. Realization from E16 to E12
R11. Realization from E16 to E13
R12. Realization from E17 to E10
R13. Realization from E17 to E11
R14. Realization from E17 to E12
R15. Realization from E17 to E13
R16. Realization from E18 to E8
R17. Realization from E18 to E9
R18. Realization from E18 to E13
R19. Realization from E19 to E13
R20. Realization from E4 to E11
R21. Realization from E3 to E9
R22. Realization from E3 to E10
R23. Realization from E6 to E12
R24. Realization from E6 to E13
R25. Realization from E5 to E12
R26. Realization from E5 to E13
R27. Realization from E20 to E12
R28. Realization from E20 to E13
R29. Realization from E21 to E11
R30. Realization from E22 to E11
R31. Realization from E22 to E12
