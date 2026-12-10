Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 17 relationships.
Title: Protective Structure Management

Elements:
E1. Stakeholder "WildRiver Department"
E2. Grouping "<<RiskExperience>> Process interruption due to Mainframe Failure"
E3. Capability "<<Vulnerability>> Inability of quick mainframe replacement" (inside E2)
E4. Driver "<<Risk>> Process interruption"
E5. Assessment "Risk of process interruption is unacceptable"
E6. BusinessEvent "<<ThreatEvent>> Hardware failure" (inside E2)
E7. BusinessEvent "<<ThreatEvent>> Mainframe failure" (inside E2)
E8. Equipment "<<AssetAtRisk>> Mainframe" (inside E2)
E9. Goal "<<ControlObjective>> Adequate modern hard- and software"
E10. DistributionNetwork "<<ThreatAgent>> Hardware component" (inside E2)
E11. Requirement "<<ControlMeasure>> Cloud Solution"
E12. Requirement "<<ControlMeasure>> Backup Appliances"
E13. Requirement "<<ControlMeasure>> Security Appliances"
E14. BusinessEvent "<<LossEvent>> Impossibility to maintain or build new structures"
E15. BusinessActor "<<AssetAtRisk>> Population"
E16. BusinessEvent "<<ThreatEvent>> Mainframe failure"
E17. Assessment "<<HazardAssessement>> Mainframe not being easily replacable"
E18. BusinessObject "<<AssetAtRisk>> Budget(Extra work needed)"
E19. BusinessEvent "<<LossEvent>> Status of structure lost"

Relationships:
R1. Association from E5 to E9
R2. Realization from E11 to E9
R3. Realization from E12 to E9
R4. Association from E4 to E5
R5. Influence from E4 to E17
R6. Association from E1 to E5
R7. Association from E2 to E4
R8. Association from E3 to E6
R9. Triggering from E6 to E7
R10. Assignment from E10 to E6
R11. Association from E8 to E7
R12. Realization from E13 to E9
R13. Association from E17 to E16
R14. Serving from E16 to E14
R15. Serving from E16 to E19
R16. Serving from E14 to E15
R17. Association from E19 to E18
