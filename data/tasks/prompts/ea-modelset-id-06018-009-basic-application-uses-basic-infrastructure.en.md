Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 16 relationships.
Title: 009 Basic Application uses Basic Infrastructure

Elements:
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

Relationships:
R1. Assignment from E2 to E1 "perform"
R2. Realization from E5 to E1 "Realize"
R3. Access with accessType=Write from E5 to E4 "Access"
R4. Composition from E3 to E2 "Compose"
R5. Assignment from E3 to E5 "perform"
R6. Serving from E6 to E5
R7. Serving from E7 to E3
R8. Assignment from E7 to E6
R9. Realization from E9 to E6
R10. Access with accessType=Write from E9 to E8
R11. Composition from E10 to E7
R12. Assignment from E10 to E9
R13. Assignment from E10 to E11
R14. Assignment from E10 to E8
R15. Realization from E8 to E4
R16. Realization from E11 to E3
