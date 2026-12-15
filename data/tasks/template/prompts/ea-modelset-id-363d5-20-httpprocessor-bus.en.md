Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 11 relationships.
Title: 20-HTTPProcessor & Bus

Elements:
E1. Label (no label)
E2. TechnologyFunction "HTTPProcessor"
E3. Path "<owner>/<app>/c"
E4. TechnologyFunction "CommandProcessor"
E5. TechnologyFunction "AppPartition"
E6. Path "<owner>/<app>/q"
E7. TechnologyFunction "QueryProcessor"
E8. Path "HTTPProcessorSender"
E9. TechnologyFunction "IBus"
E10. TechnologyFunction "HTTPProcessorController"

Relationships:
R1. Flow from E2 to E3 "[]"
R2. Flow from E2 to E6 "[]"
R3. Flow from E10 to E8
R4. Association from E9 to E6 "[]"
R5. Association from E9 to E3 "[]"
R6. Flow from E8 to E2
R7. Flow from E3 to E4
R8. Flow from E6 to E7 "[]"
R9. Aggregation from E5 to E7 "[]"
R10. Flow from E5 to E9
R11. Aggregation from E5 to E4
