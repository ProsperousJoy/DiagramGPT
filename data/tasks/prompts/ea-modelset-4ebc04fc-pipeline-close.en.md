Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 4 elements and 3 relationships.
Title: Pipeline - Close()

Elements:
E1. TechnologyFunction "Pipeline.Close()"
E2. Requirement "Greacefull Shutdown"
E3. Path "stdin"
E4. Path "stdout: last"

Relationships:
R1. Triggering from E1 to E3 "1. close"
R2. Triggering from E1 to E4 "2. range"
R3. Realization from E1 to E2
