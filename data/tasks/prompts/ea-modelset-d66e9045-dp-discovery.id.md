Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 4 elemen dan 3 hubungan.
Judul: dp-discovery

Elemen:
E1. ApplicationFunction "Data Provider Discovery"
E2. ApplicationFunction "Participant Lookup"
E3. DataObject "Participant Identifier"
E4. ApplicationComponent "Participant Directory"

Hubungan:
R1. Assignment dari E4 ke E2
R2. Serving dari E2 ke E1
R3. Access dengan accessType=Write dari E2 ke E3
