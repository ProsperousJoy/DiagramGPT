Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: pod & Pod

Elements:
E1. Node "pod"
E2. Device "Host"
E3. Node "Container"
E4. Artifact "Container Image"
E5. Artifact "Pod"

Relationships:
R1. Assignment from E1 to E3 "1+"
R2. Assignment from E3 to E4
R3. Assignment from E1 to E5
R4. Association from E2 to E1 "like"
