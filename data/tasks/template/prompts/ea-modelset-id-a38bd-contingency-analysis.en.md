Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 3 relationships.
Title: Contingency Analysis

Elements:
E1. DataObject "Power System State"
E2. ApplicationFunction "Contingency Analysis"
E3. DataObject "Contingency Violations"
E4. ApplicationFunction "Severity Ranking of Contingency Violations" (inside E2)
E5. ApplicationFunction "Scenario Simulator" (inside E2)
E6. DataObject "Equipment and Connectivity Model"

Relationships:
R1. Access with accessType=Read from E2 to E1
R2. Access with accessType=Read from E2 to E6
R3. Access with accessType=Write from E2 to E3
