Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 11 hubungan.
Judul: 15.4.2 Dynamic Security Assessment

Elemen:
E1. DataObject "Power System State"
E2. DataObject "Market solution"
E3. DataObject "Dynamic base-case"
E4. DataObject "DSA Contingencies"
E5. DataObject "Synchronous Generator Dynamics Models"
E6. DataObject "Transmission network model"
E7. ApplicationFunction "Dynamic Security Assessment"
E8. DataObject "Granular RES Models"
E9. ApplicationFunction "Small Signal Stability Assessment" (di dalam E7)
E10. DataObject "Dynamic Security Violations"
E11. ApplicationFunction "Transient Stability Assessment" (di dalam E7)
E12. DataObject "Load Forecast"
E13. DataObject "EMT Stability Violations" (di dalam E10)
E14. ApplicationFunction "Frequency Stability" (di dalam E7)
E15. ApplicationFunction "Electro-magnetic Transient Stability Assessment" (di dalam E11)
E16. ApplicationFunction "Voltage Stability Assessment" (di dalam E7)
E17. DataObject "Outages"
E18. DataObject "Variable Energy Resource Forecast"

Hubungan:
R1. Access dengan accessType=Read dari E7 ke E6
R2. Access dengan accessType=Read dari E7 ke E12
R3. Access dengan accessType=Read dari E7 ke E5
R4. Access dengan accessType=Write dari E7 ke E10
R5. Access dengan accessType=Read dari E7 ke E4
R6. Access dengan accessType=ReadWrite dari E7 ke E3
R7. Access dengan accessType=Read dari E7 ke E17
R8. Access dengan accessType=Read dari E7 ke E18
R9. Access dengan accessType=Read dari E7 ke E8
R10. Access dengan accessType=Read dari E7 ke E1
R11. Access dengan accessType=Read dari E7 ke E2
