Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 25 relationships.
Title: 010 Write Answer Process, supported by MS Word and a Standalone PC

Elements:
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

Relationships:
R1. Assignment from E14 to E16
R2. Assignment from E14 to E15
R3. Assignment from E14 to E13
R4. Assignment from E14 to E12
R5. Realization from E15 to E6
R6. Realization from E16 to E8
R7. Realization from E13 to E10
R8. Access with accessType=Write from E13 to E16
R9. Realization from E12 to E9
R10. Access with accessType=Write from E12 to E15
R11. Serving from E10 to E7
R12. Serving from E9 to E7
R13. Assignment from E11 to E10
R14. Assignment from E11 to E9
R15. Serving from E11 to E8
R16. Assignment from E8 to E7
R17. Composition from E8 to E5
R18. Access with accessType=Write from E7 to E6
R19. Realization from E7 to E4
R20. Realization from E6 to E1
R21. Assignment from E5 to E4
R22. Serving from E5 to E3
R23. Serving from E4 to E2
R24. Assignment from E3 to E2
R25. Access with accessType=Write from E2 to E1
