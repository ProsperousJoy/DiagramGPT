Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 5 hubungan.
Judul: PowSyBI - OpenLoadFlow Realization

Elemen:
E1. ApplicationFunction "Symmetric Power Flow Analysis"
E2. DataObject "Power System State"
E3. ApplicationFunction "Contingency Analysis"
E4. DataObject "Contingency Violations"
E5. ApplicationComponent "PowSyBI"
E6. ApplicationComponent "Open Load Flow" (di dalam E5)

Hubungan:
R1. Realization dari E6 ke E3
R2. Realization dari E6 ke E1
R3. Access dengan accessType=Read dari E3 ke E2
R4. Access dengan accessType=Write dari E3 ke E4
R5. Access dengan accessType=Write dari E1 ke E2
