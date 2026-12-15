Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 7 hubungan.
Judul: PowSyBI - OpenLoadFlow Detailed

Elemen:
E1. ApplicationFunction "Power Flow Analysis"
E2. DataObject "Power System State"
E3. ApplicationFunction "Contingency Analysis"
E4. DataObject "Contingency Violations"
E5. ApplicationFunction "Asymmetric Power Flow Analysis"
E6. ApplicationFunction "Symmetric Power Flow Analysis"
E7. ApplicationComponent "PowSyBI"
E8. ApplicationComponent "Open Load Flow" (di dalam E7)

Hubungan:
R1. Realization dari E8 ke E3
R2. Realization dari E8 ke E6
R3. Access dengan accessType=Read dari E3 ke E2
R4. Access dengan accessType=Write dari E3 ke E4
R5. Access dengan accessType=Write dari E6 ke E2
R6. Specialization dari E1 ke E6
R7. Specialization dari E1 ke E5
