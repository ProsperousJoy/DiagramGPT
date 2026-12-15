Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 5 relationships.
Title: SOGNO State Estimation Detailed

Elements:
E1. DataObject "CGMES-EQ"
E2. DataObject "CGMES-TP"
E3. ApplicationFunction "State Estimation"
E4. DataObject "State variables"
E5. DataObject "Phasor measurement unit data"
E6. ApplicationComponent "SOGNO"
E7. ApplicationComponent "pyvolt" (inside E6)

Relationships:
R1. Access with accessType=Read from E3 to E5
R2. Access with accessType=Write from E3 to E4
R3. Access with accessType=Read from E3 to E1
R4. Access with accessType=Read from E3 to E2
R5. Realization from E7 to E3
