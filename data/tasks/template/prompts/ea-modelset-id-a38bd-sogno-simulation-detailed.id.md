Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 12 hubungan.
Judul: SOGNO Simulation Detailed

Elemen:
E1. DataObject "CGMES-SSH"
E2. ApplicationFunction "CIM-CGMES-Import"
E3. DataObject "CGMES-SV"
E4. DataObject "Network Model"
E5. ApplicationFunction "Power Flow Analysis"
E6. ApplicationFunction "Dynamic simulation"
E7. DataObject "Dynamic simulation result ?"
E8. DataObject "State variables"
E9. DataObject "CGMES-TP"
E10. DataObject "CGMES-EQ"
E11. ApplicationComponent "SOGNO"
E12. ApplicationComponent "DPsim" (di dalam E11)
E13. ApplicationComponent "CIMpy/CIM++" (di dalam E11)

Hubungan:
R1. Access dengan accessType=Write dari E6 ke E7
R2. Access dengan accessType=Read dari E6 ke E8
R3. Realization dari E12 ke E6
R4. Realization dari E12 ke E5
R5. Access dengan accessType=Write dari E5 ke E8
R6. Access dengan accessType=Read dari E5 ke E4
R7. Access dengan accessType=Read dari E2 ke E1
R8. Access dengan accessType=Read dari E2 ke E3
R9. Access dengan accessType=Read dari E2 ke E9
R10. Access dengan accessType=Read dari E2 ke E10
R11. Access dengan accessType=Write dari E2 ke E4
R12. Realization dari E13 ke E2
