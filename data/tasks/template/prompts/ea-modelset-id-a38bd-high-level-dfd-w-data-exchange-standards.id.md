Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 14 hubungan.
Judul: High level DFD w Data Exchange Standards

Elemen:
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

Hubungan:
R1. Access dengan accessType=Write dari E4 ke E6
R2. Access dengan accessType=Read dari E4 ke E5
R3. Association dari E11 ke E6
R4. Access dengan accessType=Write dari E2 ke E3
R5. Association dari E13 ke E5
R6. Association dari E1 ke E3
R7. Association dari E12 ke E7
R8. Access dengan accessType=Read dari E8 ke E7
R9. Access dengan accessType=Read dari E8 ke E3
R10. Association dari E10 ke E14
R11. Access dengan accessType=Read dari E9 ke E6
R12. Access dengan accessType=Read dari E9 ke E10
R13. Access dengan accessType=Write dari E9 ke E7
R14. Access dengan accessType=Read dari E9 ke E3
