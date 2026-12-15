Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 20 relationships.
Title: Hazard Monitoring Risk Analysis

Elements:
E1. Grouping "<<RiskExperience>>"
E2. Capability "<<Vulnerability>> Inability to detect network attacks" (inside E1)
E3. Equipment "<<AssetAtRisk>> Mainframe Webserver" (inside E1)
E4. BusinessEvent "<<ThreatEvent >> DDOS attack" (inside E1)
E5. BusinessEvent "<<Threat>> Unsecured Channel" (inside E1)
E6. BusinessEvent "<<ThreatEvent>> Resource become unreachable and unresponsive" (inside E1)
E7. BusinessActor "<<ThreatAgent>> Black Hat Hacker" (inside E1)
E8. Driver "<<Risk>> Process interruption"
E9. BusinessActor "<<AssetAtRisk>> WildRiver Image and Reputation"
E10. Assessment "Risk of Denial of Services, Jeopardize our monitoring process"
E11. BusinessEvent "<<LossEvent>> Device become dysfunctional and people get injured due to an unprecendented avalanche"
E12. BusinessActor "<<AssetAtRisk>> Safety of the Population"
E13. Goal "<<Control objective>> Software and Hardware Configuration"
E14. Assessment "<<HazardAssessement>> Hazard Management process Interruption"
E15. BusinessEvent "<<ThreatEvent>> Collateral Damage from disruption of service due to Cyber Attacks for a week"
E16. Requirement "<<Control measure>> Introduce Cloud Service"
E17. AndJunction "Junction"
E18. Requirement "<<Control measure>> Install Anti DDOS software"
E19. Requirement "<<Control measure>> Firewall Reconfiguration"
E20. Requirement "<<Control measure>> Increase BandWidth"
E21. Requirement "<<Control measure>> Build Redundancy Infrastructure"

Relationships:
R1. Association from E1 to E8
R2. Assignment from E7 to E4
R3. Association from E5 to E4
R4. Association from E5 to E6
R5. Association from E6 to E3
R6. Triggering from E6 to E17
R7. Association from E2 to E4
R8. Association from E8 to E10
R9. Influence from E8 to E14
R10. Association from E14 to E15
R11. Influence from E13 to E10
R12. Aggregation from E16 to E20
R13. Aggregation from E16 to E21
R14. Aggregation from E16 to E19
R15. Aggregation from E16 to E18
R16. Association from E16 to E13
R17. Association from E11 to E9
R18. Association from E11 to E12
R19. Triggering from E15 to E17
R20. Triggering from E17 to E11
