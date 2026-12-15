Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 5 relationships.
Title: PowSyBI - OpenLoadFlow Realization

Elements:
E1. ApplicationFunction "Symmetric Power Flow Analysis"
E2. DataObject "Power System State"
E3. ApplicationFunction "Contingency Analysis"
E4. DataObject "Contingency Violations"
E5. ApplicationComponent "PowSyBI"
E6. ApplicationComponent "Open Load Flow" (inside E5)

Relationships:
R1. Realization from E6 to E3
R2. Realization from E6 to E1
R3. Access with accessType=Read from E3 to E2
R4. Access with accessType=Write from E3 to E4
R5. Access with accessType=Write from E1 to E2
