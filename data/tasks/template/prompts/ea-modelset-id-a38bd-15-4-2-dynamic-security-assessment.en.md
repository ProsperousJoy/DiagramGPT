Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 11 relationships.
Title: 15.4.2 Dynamic Security Assessment

Elements:
E1. DataObject "Power System State"
E2. DataObject "Market solution"
E3. DataObject "Dynamic base-case"
E4. DataObject "DSA Contingencies"
E5. DataObject "Synchronous Generator Dynamics Models"
E6. DataObject "Transmission network model"
E7. ApplicationFunction "Dynamic Security Assessment"
E8. DataObject "Granular RES Models"
E9. ApplicationFunction "Small Signal Stability Assessment" (inside E7)
E10. DataObject "Dynamic Security Violations"
E11. ApplicationFunction "Transient Stability Assessment" (inside E7)
E12. DataObject "Load Forecast"
E13. DataObject "EMT Stability Violations" (inside E10)
E14. ApplicationFunction "Frequency Stability" (inside E7)
E15. ApplicationFunction "Electro-magnetic Transient Stability Assessment" (inside E11)
E16. ApplicationFunction "Voltage Stability Assessment" (inside E7)
E17. DataObject "Outages"
E18. DataObject "Variable Energy Resource Forecast"

Relationships:
R1. Access with accessType=Read from E7 to E6
R2. Access with accessType=Read from E7 to E12
R3. Access with accessType=Read from E7 to E5
R4. Access with accessType=Write from E7 to E10
R5. Access with accessType=Read from E7 to E4
R6. Access with accessType=ReadWrite from E7 to E3
R7. Access with accessType=Read from E7 to E17
R8. Access with accessType=Read from E7 to E18
R9. Access with accessType=Read from E7 to E8
R10. Access with accessType=Read from E7 to E1
R11. Access with accessType=Read from E7 to E2
