Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 13 relationships.
Title: SMP trust relations

Elements:
E1. ApplicationFunction "Routing Metadata Discovery"
E2. ApplicationService "Publish meta-data"
E3. ApplicationProcess "Publish SMP location"
E4. ApplicationService "Register SMP"
E5. ApplicationProcess "SMP Registration"
E6. ApplicationComponent "TOOP Connector"
E7. DataObject "Signed meta-data"
E8. ApplicationComponent "SMP"
E9. ApplicationProcess "SMP Validation" (inside E5)
E10. ApplicationComponent "BDXL"
E11. DataObject "SMP Certificate"

Relationships:
R1. Assignment from E8 to E3
R2. Access with accessType=Read from E8 to E11
R3. Assignment from E8 to E2
R4. Access with accessType=Write from E8 to E7
R5. Assignment from E10 to E5
R6. Serving from E4 to E3
R7. Realization from E5 to E4
R8. Access with accessType=Read from E9 to E11
R9. Assignment from E6 to E1
R10. Access with accessType=Read from E6 to E11
R11. Access with accessType=Read from E6 to E7
R12. Serving from E2 to E1
R13. Association from E7 to E11 "sealed using"
