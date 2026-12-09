Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 10 hubungan.
Judul: isa-routing-discovery

Elemen:
E1. DataObject "DP Routing Metadata"
E2. DataObject "DP Information"
E3. ApplicationFunction "Routing Metadata Discovery"
E4. ApplicationFunction "Capability Lookup"
E5. ApplicationFunction "Dynamic Service Location"
E6. DataObject "Routing Metadata"
E7. DataObject "Capability Service Location"
E8. ApplicationComponent "SMP"
E9. ApplicationComponent "BDXL"

Hubungan:
R1. Access dengan accessType=Read dari E3 ke E2
R2. Access dengan accessType=Write dari E3 ke E1
R3. Serving dari E4 ke E3
R4. Access dengan accessType=Write dari E4 ke E6
R5. Access dengan accessType=Read dari E4 ke E7
R6. Serving dari E5 ke E3
R7. Access dengan accessType=Write dari E5 ke E7
R8. Assignment dari E8 ke E4
R9. Assignment dari E9 ke E5
R10. Specialization dari E1 ke E6
