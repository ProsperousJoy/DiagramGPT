Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 7 relationships.
Title: Event Management Detailed

Elements:
E1. DataObject "Dynamic Stability Limits"
E2. DataObject "Voltage Stability Violations"
E3. ApplicationFunction "Event Management"
E4. DataObject "Root Cause"
E5. ApplicationFunction "SCADA"
E6. DataObject "Telemetry Set"
E7. ApplicationFunction "Alarm Management" (inside E3)
E8. DataObject "Phasor measurement unit data"
E9. DataObject "Power System State"

Relationships:
R1. Access with accessType=Write from E5 to E6
R2. Access with accessType=Read from E3 to E1
R3. Access with accessType=Read from E3 to E2
R4. Access with accessType=Read from E3 to E6
R5. Access with accessType=Read from E3 to E8
R6. Access with accessType=Read from E3 to E9
R7. Access with accessType=Write from E3 to E4
