Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 23 hubungan.
Judul: Damage Management Risk Analysis

Elemen:
E1. Grouping "<<RiskExperience>> Process interruption due to Mainframe Failure"
E2. Stakeholder "WildRiver Department"
E3. Capability "<<Vulnerability>> Inability of quick mainframe replacement" (di dalam E1)
E4. Equipment "<<AssetAtRisk>> Mainframe" (di dalam E1)
E5. Driver "<<Risk>> Process interruption"
E6. Assessment "Risk of process interruption is unacceptable"
E7. BusinessEvent "<<ThreatEvent>> Hardware failure" (di dalam E1)
E8. BusinessEvent "<<ThreatEvent>> Mainframe failure" (di dalam E1)
E9. Goal "<<ControlObjective>> Adequate modern hard- and software"
E10. DistributionNetwork "<<ThreatAgent>> Hardware component" (di dalam E1)
E11. Requirement "<<ControlMeasure>> Cloud Solution"
E12. Requirement "<<ControlMeasure>> Backup Appliances"
E13. Requirement "<<ControlMeasure>> Security Appliances"
E14. Capability "<<Vulnerability>> Inability to fix the damage."
E15. Assessment "<<HazardAssessement>> Damage fix is not possible."
E16. BusinessActor "<<AssetAtRisk>> WildRiver Image and Reputation"
E17. BusinessEvent "<<ThreatEvent>> Avalanche breaks snow bridge"
E18. BusinessEvent "<<LossEvent>> Avalanche snow bridge faillure"
E19. BusinessEvent "<<LossEvent>> Injure/kill people"
E20. AndJunction "Junction"
E21. BusinessEvent "<<ThreatEvent>> Heavy snow falling"
E22. BusinessEvent "<<ThreatEvent>> Another Avalanche"
E23. BusinessActor "<<AssetAtRisk>> Population"
E24. BusinessEvent "<<ThreatEvent>> Heavy snow falling"

Hubungan:
R1. Association dari E6 ke E9
R2. Realization dari E11 ke E9
R3. Realization dari E12 ke E9
R4. Association dari E5 ke E6
R5. Influence dari E5 ke E15
R6. Association dari E2 ke E6
R7. Association dari E1 ke E5
R8. Association dari E3 ke E7
R9. Triggering dari E7 ke E8
R10. Assignment dari E10 ke E7
R11. Triggering dari E8 ke E20
R12. Association dari E4 ke E8
R13. Association dari E15 ke E17
R14. Association dari E17 ke E14
R15. Triggering dari E17 ke E18
R16. Association dari E19 ke E23
R17. Association dari E19 ke E16
R18. Realization dari E13 ke E9
R19. Triggering dari E18 ke E20
R20. Triggering dari E22 ke E20
R21. Triggering dari E24 ke E17
R22. Triggering dari E21 ke E22
R23. Triggering dari E20 ke E19
