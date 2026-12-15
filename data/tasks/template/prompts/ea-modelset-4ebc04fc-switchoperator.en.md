Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 12 relationships.
Title: SwitchOperator

Elements:
E1. Requirement "Switch"
E2. TechnologyFunction "ISyncOperator"
E3. TechnologyFunction "SwitchOperator"
E4. TechnologyFunction "branch"
E5. TechnologyProcess "DoSync()"
E6. TechnologyProcess "Prepare()"
E7. TechnologyFunction "ISwitch switchLogic"
E8. Artifact "currentBranchName"
E9. TechnologyProcess "Switch()"

Relationships:
R1. Realization from E3 to E1
R2. Aggregation from E3 to E4 "map[string]ISyncOperator"
R3. Specialization from E3 to E2
R4. Aggregation from E3 to E7
R5. Composition from E3 to E6
R6. Composition from E3 to E5
R7. Composition from E7 to E9
R8. Specialization from E4 to E2
R9. Serving from E9 to E6 "work -> Branch name"
R10. Access with accessType=Write from E6 to E8
R11. Triggering from E5 to E4
R12. Access with accessType=Read from E5 to E8
