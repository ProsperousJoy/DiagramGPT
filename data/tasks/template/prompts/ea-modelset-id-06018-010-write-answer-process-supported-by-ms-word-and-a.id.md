Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 25 hubungan.
Judul: 010 Write Answer Process, supported by MS Word and a Standalone PC

Elemen:
E1. BusinessObject "Answer (Business Object)"
E2. BusinessProcess "Write Answer (Business Process)"
E3. BusinessRole "Customer Support (Business Role)"
E4. ApplicationService "[MS Word] Document Creation (Application Service)"
E5. ApplicationInterface "[MS Word] GUI (Application Interface)"
E6. DataObject "Word Document (Data Object)"
E7. ApplicationFunction "[MS Word] Editing (Application Function)"
E8. ApplicationComponent "[MS Word] Word Processing (Application Component)"
E9. TechnologyService "Windows File Storage (Technology Service)"
E10. TechnologyService "Windows Application Execution (Technology Service)"
E11. TechnologyInterface "Windows APIs (Technology Interface)"
E12. TechnologyFunction "File System (Technology Function)"
E13. TechnologyFunction "Windows Binary Execution (Technology Function)"
E14. Node "Desktop or Laptop PC (Node)"
E15. Artifact "foo.docx (Artifact)"
E16. Artifact "word.exe (Artifact)"

Hubungan:
R1. Assignment dari E14 ke E16
R2. Assignment dari E14 ke E15
R3. Assignment dari E14 ke E13
R4. Assignment dari E14 ke E12
R5. Realization dari E15 ke E6
R6. Realization dari E16 ke E8
R7. Realization dari E13 ke E10
R8. Access dengan accessType=Write dari E13 ke E16
R9. Realization dari E12 ke E9
R10. Access dengan accessType=Write dari E12 ke E15
R11. Serving dari E10 ke E7
R12. Serving dari E9 ke E7
R13. Assignment dari E11 ke E10
R14. Assignment dari E11 ke E9
R15. Serving dari E11 ke E8
R16. Assignment dari E8 ke E7
R17. Composition dari E8 ke E5
R18. Access dengan accessType=Write dari E7 ke E6
R19. Realization dari E7 ke E4
R20. Realization dari E6 ke E1
R21. Assignment dari E5 ke E4
R22. Serving dari E5 ke E3
R23. Serving dari E4 ke E2
R24. Assignment dari E3 ke E2
R25. Access dengan accessType=Write dari E2 ke E1
