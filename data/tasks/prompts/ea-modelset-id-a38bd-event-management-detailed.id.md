Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 7 hubungan.
Judul: Event Management Detailed

Elemen:
E1. DataObject "Dynamic Stability Limits"
E2. DataObject "Voltage Stability Violations"
E3. ApplicationFunction "Event Management"
E4. DataObject "Root Cause"
E5. ApplicationFunction "SCADA"
E6. DataObject "Telemetry Set"
E7. ApplicationFunction "Alarm Management" (di dalam E3)
E8. DataObject "Phasor measurement unit data"
E9. DataObject "Power System State"

Hubungan:
R1. Access dengan accessType=Write dari E5 ke E6
R2. Access dengan accessType=Read dari E3 ke E1
R3. Access dengan accessType=Read dari E3 ke E2
R4. Access dengan accessType=Read dari E3 ke E6
R5. Access dengan accessType=Read dari E3 ke E8
R6. Access dengan accessType=Read dari E3 ke E9
R7. Access dengan accessType=Write dari E3 ke E4
