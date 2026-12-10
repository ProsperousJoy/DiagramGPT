Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 5 hubungan.
Judul: SOGNO State Estimation Detailed

Elemen:
E1. DataObject "CGMES-EQ"
E2. DataObject "CGMES-TP"
E3. ApplicationFunction "State Estimation"
E4. DataObject "State variables"
E5. DataObject "Phasor measurement unit data"
E6. ApplicationComponent "SOGNO"
E7. ApplicationComponent "pyvolt" (di dalam E6)

Hubungan:
R1. Access dengan accessType=Read dari E3 ke E5
R2. Access dengan accessType=Write dari E3 ke E4
R3. Access dengan accessType=Read dari E3 ke E1
R4. Access dengan accessType=Read dari E3 ke E2
R5. Realization dari E7 ke E3
