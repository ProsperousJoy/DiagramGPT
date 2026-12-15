Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 4 hubungan.
Judul: isa-toop-eid-overview

Elemen:
E1. ApplicationComponent "TOOP User Management"
E2. ApplicationFunction "User Identification" (di dalam E1)
E3. ApplicationFunction "User Request Management" (di dalam E1)
E4. ApplicationFunction "Record Matching" (di dalam E1)
E5. ApplicationComponent "eIDAS eID"
E6. ApplicationFunction "Authentication Provision" (di dalam E5)
E7. ApplicationFunction "Attribute Provision" (di dalam E5)
E8. ApplicationComponent "eIDAS Node" (di dalam E5)

Hubungan:
R1. Serving dari E6 ke E2
R2. Serving dari E7 ke E2
R3. Assignment dari E8 ke E6
R4. Assignment dari E8 ke E7
