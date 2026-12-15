Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 6 hubungan.
Judul: isa-dp-dicovery

Elemen:
E1. DataObject "DP Lookup Criteria"
E2. DataObject "DP Information"
E3. ApplicationFunction "Data Provider Discovery"
E4. ApplicationFunction "Participant Lookup"
E5. DataObject "Participant Information"
E6. ApplicationComponent "Participant Directory"

Hubungan:
R1. Access dengan accessType=Write dari E3 ke E2
R2. Access dengan accessType=Read dari E3 ke E1
R3. Serving dari E4 ke E3
R4. Access dengan accessType=Write dari E4 ke E5
R5. Assignment dari E6 ke E4
R6. Specialization dari E2 ke E5
