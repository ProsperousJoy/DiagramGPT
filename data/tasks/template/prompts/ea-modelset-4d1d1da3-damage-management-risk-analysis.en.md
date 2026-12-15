Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 23 relationships.
Title: Damage Management Risk Analysis

Elements:
E1. Grouping "<<RiskExperience>> Process interruption due to Mainframe Failure"
E2. Stakeholder "WildRiver Department"
E3. Capability "<<Vulnerability>> Inability of quick mainframe replacement" (inside E1)
E4. Equipment "<<AssetAtRisk>> Mainframe" (inside E1)
E5. Driver "<<Risk>> Process interruption"
E6. Assessment "Risk of process interruption is unacceptable"
E7. BusinessEvent "<<ThreatEvent>> Hardware failure" (inside E1)
E8. BusinessEvent "<<ThreatEvent>> Mainframe failure" (inside E1)
E9. Goal "<<ControlObjective>> Adequate modern hard- and software"
E10. DistributionNetwork "<<ThreatAgent>> Hardware component" (inside E1)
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

Relationships:
R1. Association from E6 to E9
R2. Realization from E11 to E9
R3. Realization from E12 to E9
R4. Association from E5 to E6
R5. Influence from E5 to E15
R6. Association from E2 to E6
R7. Association from E1 to E5
R8. Association from E3 to E7
R9. Triggering from E7 to E8
R10. Assignment from E10 to E7
R11. Triggering from E8 to E20
R12. Association from E4 to E8
R13. Association from E15 to E17
R14. Association from E17 to E14
R15. Triggering from E17 to E18
R16. Association from E19 to E23
R17. Association from E19 to E16
R18. Realization from E13 to E9
R19. Triggering from E18 to E20
R20. Triggering from E22 to E20
R21. Triggering from E24 to E17
R22. Triggering from E21 to E22
R23. Triggering from E20 to E19
