Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 14 relationships.
Title: High level DFD w Data Exchange Standards

Elements:
E1. ApplicationService "IEC 61970-452 Equipment (EQ)"
E2. ApplicationFunction "Network Model Management"
E3. DataObject "Equipment and Connectivity Model"
E4. ApplicationFunction "SCADA"
E5. DataObject "Telemetry"
E6. DataObject "Telemetry Set"
E7. DataObject "Power System State"
E8. ApplicationFunction "Contingency Analysis"
E9. ApplicationFunction "State Estimation"
E10. DataObject "Outages"
E11. ApplicationService "IEC 61970-451 Measurements"
E12. ApplicationService "IEC 61970-456 State Variables (SV)"
E13. ApplicationService "DNP3"
E14. ApplicationService "IEC 61970-456 Steady State Hypothesis (SSH)"

Relationships:
R1. Access with accessType=Write from E4 to E6
R2. Access with accessType=Read from E4 to E5
R3. Association from E11 to E6
R4. Access with accessType=Write from E2 to E3
R5. Association from E13 to E5
R6. Association from E1 to E3
R7. Association from E12 to E7
R8. Access with accessType=Read from E8 to E7
R9. Access with accessType=Read from E8 to E3
R10. Association from E10 to E14
R11. Access with accessType=Read from E9 to E6
R12. Access with accessType=Read from E9 to E10
R13. Access with accessType=Write from E9 to E7
R14. Access with accessType=Read from E9 to E3
