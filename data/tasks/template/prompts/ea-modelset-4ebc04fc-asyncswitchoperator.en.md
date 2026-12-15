Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 8 relationships.
Title: AsyncSwitchOperator

Elements:
E1. TechnologyFunction "IAsyncOperator"
E2. TechnologyFunction "AsyncSwitchOperator"
E3. Requirement "Async Messaging Pipelines With Branches"
E4. TechnologyFunction "IAsyncPipeline"
E5. TechnologyFunction "branch"
E6. TechnologyProcess "DoAsync()"
E7. TechnologyFunction "ISwitch switchLogic"

Relationships:
R1. Realization from E2 to E3
R2. Specialization from E2 to E1
R3. Aggregation from E2 to E5 "[]"
R4. Composition from E2 to E6
R5. Aggregation from E2 to E7
R6. Specialization from E5 to E4
R7. Triggering from E6 to E5 "SendAsync()"
R8. Serving from E7 to E6 "work -> Branch name"
