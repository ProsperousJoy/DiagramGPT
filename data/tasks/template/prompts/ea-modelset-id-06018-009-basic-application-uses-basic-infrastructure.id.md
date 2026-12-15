Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 16 hubungan.
Judul: 009 Basic Application uses Basic Infrastructure

Elemen:
E1. ApplicationService "(Application Service)"
E2. ApplicationInterface "(Application Interface)"
E3. ApplicationComponent "(Application Component)"
E4. DataObject "(Data Object)"
E5. ApplicationFunction "(Application Function)"
E6. TechnologyService "(Technology Service)"
E7. TechnologyInterface "(Technology Interface)"
E8. Artifact ""Data" Bytes (Artifact)"
E9. TechnologyFunction "(Technology Function)"
E10. Node "(Node)"
E11. Artifact ""Executable" Bytes (Artifact)"

Hubungan:
R1. Assignment dari E2 ke E1 "perform"
R2. Realization dari E5 ke E1 "Realize"
R3. Access dengan accessType=Write dari E5 ke E4 "Access"
R4. Composition dari E3 ke E2 "Compose"
R5. Assignment dari E3 ke E5 "perform"
R6. Serving dari E6 ke E5
R7. Serving dari E7 ke E3
R8. Assignment dari E7 ke E6
R9. Realization dari E9 ke E6
R10. Access dengan accessType=Write dari E9 ke E8
R11. Composition dari E10 ke E7
R12. Assignment dari E10 ke E9
R13. Assignment dari E10 ke E11
R14. Assignment dari E10 ke E8
R15. Realization dari E8 ke E4
R16. Realization dari E11 ke E3
