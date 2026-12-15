Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 8 hubungan.
Judul: dp-discovery-realization

Elemen:
E1. ApplicationFunction "Data Provider Discovery"
E2. ApplicationFunction "Routing Metadata Discovery"
E3. ApplicationFunction "Participant Lookup"
E4. ApplicationFunction "Capability Lookup"
E5. DataObject "Participant Identifier"
E6. DataObject "Routing Metadata"
E7. ApplicationComponent "Participant Directory"
E8. ApplicationComponent "SMP"

Hubungan:
R1. Assignment dari E8 ke E4
R2. Access dengan accessType=Read dari E8 ke E5
R3. Assignment dari E7 ke E3
R4. Serving dari E3 ke E1
R5. Access dengan accessType=Write dari E3 ke E5
R6. Serving dari E4 ke E2
R7. Access dengan accessType=Write dari E4 ke E6
R8. Access dengan accessType=Read dari E4 ke E5
