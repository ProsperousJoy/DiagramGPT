Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 4 elements and 3 relationships.
Title: Container Runtime

Elements:
E1. SystemSoftware "Container Runtime"
E2. SystemSoftware "containerd"
E3. SystemSoftware "Docker"
E4. SystemSoftware "CRI-O"

Relationships:
R1. Realization from E3 to E1
R2. Realization from E4 to E1
R3. Realization from E2 to E1
