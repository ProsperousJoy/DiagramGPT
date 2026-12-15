Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 17 hubungan.
Judul: Protective Structure Management

Elemen:
E1. Stakeholder "WildRiver Department"
E2. Grouping "<<RiskExperience>> Process interruption due to Mainframe Failure"
E3. Capability "<<Vulnerability>> Inability of quick mainframe replacement" (di dalam E2)
E4. Driver "<<Risk>> Process interruption"
E5. Assessment "Risk of process interruption is unacceptable"
E6. BusinessEvent "<<ThreatEvent>> Hardware failure" (di dalam E2)
E7. BusinessEvent "<<ThreatEvent>> Mainframe failure" (di dalam E2)
E8. Equipment "<<AssetAtRisk>> Mainframe" (di dalam E2)
E9. Goal "<<ControlObjective>> Adequate modern hard- and software"
E10. DistributionNetwork "<<ThreatAgent>> Hardware component" (di dalam E2)
E11. Requirement "<<ControlMeasure>> Cloud Solution"
E12. Requirement "<<ControlMeasure>> Backup Appliances"
E13. Requirement "<<ControlMeasure>> Security Appliances"
E14. BusinessEvent "<<LossEvent>> Impossibility to maintain or build new structures"
E15. BusinessActor "<<AssetAtRisk>> Population"
E16. BusinessEvent "<<ThreatEvent>> Mainframe failure"
E17. Assessment "<<HazardAssessement>> Mainframe not being easily replacable"
E18. BusinessObject "<<AssetAtRisk>> Budget(Extra work needed)"
E19. BusinessEvent "<<LossEvent>> Status of structure lost"

Hubungan:
R1. Association dari E5 ke E9
R2. Realization dari E11 ke E9
R3. Realization dari E12 ke E9
R4. Association dari E4 ke E5
R5. Influence dari E4 ke E17
R6. Association dari E1 ke E5
R7. Association dari E2 ke E4
R8. Association dari E3 ke E6
R9. Triggering dari E6 ke E7
R10. Assignment dari E10 ke E6
R11. Association dari E8 ke E7
R12. Realization dari E13 ke E9
R13. Association dari E17 ke E16
R14. Serving dari E16 ke E14
R15. Serving dari E16 ke E19
R16. Serving dari E14 ke E15
R17. Association dari E19 ke E18
