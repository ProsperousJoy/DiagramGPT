Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 7 relationships.
Title: PowSyBI - OpenLoadFlow Detailed

Elements:
E1. ApplicationFunction "Power Flow Analysis"
E2. DataObject "Power System State"
E3. ApplicationFunction "Contingency Analysis"
E4. DataObject "Contingency Violations"
E5. ApplicationFunction "Asymmetric Power Flow Analysis"
E6. ApplicationFunction "Symmetric Power Flow Analysis"
E7. ApplicationComponent "PowSyBI"
E8. ApplicationComponent "Open Load Flow" (inside E7)

Relationships:
R1. Realization from E8 to E3
R2. Realization from E8 to E6
R3. Access with accessType=Read from E3 to E2
R4. Access with accessType=Write from E3 to E4
R5. Access with accessType=Write from E6 to E2
R6. Specialization from E1 to E6
R7. Specialization from E1 to E5
