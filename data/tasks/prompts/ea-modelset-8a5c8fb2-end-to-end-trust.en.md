Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 10 relationships.
Title: End-to-end trust

Elements:
E1. BusinessRole "Data Consumer"
E2. BusinessRole "Data Provider"
E3. ApplicationComponent "Data Consumer System"
E4. DataObject "Data Consumer's Certificate"
E5. ApplicationComponent "Data Provider System"
E6. ApplicationProcess "Seal the TOOP Data Request"
E7. DataObject "TOOP Data Request"
E8. ApplicationProcess "Verify seal of the TOOP Data Request"

Relationships:
R1. Association from E1 to E4 "has been issued a"
R2. Serving from E3 to E1
R3. Assignment from E3 to E6
R4. Serving from E5 to E2
R5. Assignment from E5 to E8
R6. Association from E4 to E7 "used for sealing"
R7. Access with accessType=Write from E6 to E7
R8. Access with accessType=Read from E6 to E4
R9. Access with accessType=Read from E8 to E7
R10. Access with accessType=Read from E8 to E4
