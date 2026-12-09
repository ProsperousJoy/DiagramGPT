Draw the following BPMN diagram in BPMN 2.0 XML. It has 8 elements and 3 relationships.
Title: Examples - DI - Lanes and Nested Lanes

Elements:
E1. lane "Lane 1"
E2. manualTask "Manual Task" (inside E1)
E3. lane "Lane 2"
E4. lane "Lane 2 - 1" (inside E3)
E5. subProcess "Sub Process" (inside E4)
E6. lane "Lane 2 - 2" (inside E3)
E7. userTask "User Task" (inside E6)
E8. dataObjectReference "Document" (inside E6)

Relationships:
R1. dataInputAssociation from E8 to E7
R2. sequenceFlow from E2 to E5 "a"
R3. sequenceFlow from E5 to E7 "b"
