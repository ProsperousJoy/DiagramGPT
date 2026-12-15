Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 7 relationships.
Title: Persistent Store

Elements:
E1. TechnologyCollaboration "Control Plane"
E2. Device "Control Plane Node"
E3. Artifact "K8s Object"
E4. TechnologyCollaboration "Persistent Store"
E5. SystemSoftware "etcd"
E6. Grouping "OR"
E7. TechnologyCollaboration "External etcd Cluster"
E8. TechnologyCollaboration "Internal etcd Cluster"

Relationships:
R1. Assignment from E4 to E3 "[]"
R2. Aggregation from E1 to E2 "1+"
R3. Realization from E7 to E6
R4. Aggregation from E8 to E5
R5. Realization from E8 to E6
R6. Assignment from E2 to E5 "?"
R7. Realization from E6 to E4
