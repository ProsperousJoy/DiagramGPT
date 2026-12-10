Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 20 hubungan.
Judul: Hazard Monitoring Risk Analysis

Elemen:
E1. Grouping "<<RiskExperience>>"
E2. Capability "<<Vulnerability>> Inability to detect network attacks" (di dalam E1)
E3. Equipment "<<AssetAtRisk>> Mainframe Webserver" (di dalam E1)
E4. BusinessEvent "<<ThreatEvent >> DDOS attack" (di dalam E1)
E5. BusinessEvent "<<Threat>> Unsecured Channel" (di dalam E1)
E6. BusinessEvent "<<ThreatEvent>> Resource become unreachable and unresponsive" (di dalam E1)
E7. BusinessActor "<<ThreatAgent>> Black Hat Hacker" (di dalam E1)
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

Hubungan:
R1. Association dari E1 ke E8
R2. Assignment dari E7 ke E4
R3. Association dari E5 ke E4
R4. Association dari E5 ke E6
R5. Association dari E6 ke E3
R6. Triggering dari E6 ke E17
R7. Association dari E2 ke E4
R8. Association dari E8 ke E10
R9. Influence dari E8 ke E14
R10. Association dari E14 ke E15
R11. Influence dari E13 ke E10
R12. Aggregation dari E16 ke E20
R13. Aggregation dari E16 ke E21
R14. Aggregation dari E16 ke E19
R15. Aggregation dari E16 ke E18
R16. Association dari E16 ke E13
R17. Association dari E11 ke E9
R18. Association dari E11 ke E12
R19. Triggering dari E15 ke E17
R20. Triggering dari E17 ke E11
