Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 7 hubungan.
Judul: routing-metadata

Elemen:
E1. ApplicationFunction "Routing Metadata Discovery"
E2. ApplicationFunction "Capability Lookup"
E3. ApplicationFunction "Dynamic Service Location"
E4. DataObject "Routing Metadata"
E5. DataObject "Capability Service Location"
E6. ApplicationComponent "SMP"
E7. ApplicationComponent "BDXL"

Hubungan:
R1. Serving dari E2 ke E1
R2. Access dengan accessType=Write dari E2 ke E4
R3. Access dengan accessType=Read dari E2 ke E5
R4. Assignment dari E7 ke E3
R5. Assignment dari E6 ke E2
R6. Serving dari E3 ke E1
R7. Access dengan accessType=Write dari E3 ke E5
