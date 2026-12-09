Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 7 hubungan.
Judul: Persistent Store

Elemen:
E1. TechnologyCollaboration "Control Plane"
E2. Device "Control Plane Node"
E3. Artifact "K8s Object"
E4. TechnologyCollaboration "Persistent Store"
E5. SystemSoftware "etcd"
E6. Grouping "OR"
E7. TechnologyCollaboration "External etcd Cluster"
E8. TechnologyCollaboration "Internal etcd Cluster"

Hubungan:
R1. Assignment dari E4 ke E3 "[]"
R2. Aggregation dari E1 ke E2 "1+"
R3. Realization dari E7 ke E6
R4. Aggregation dari E8 ke E5
R5. Realization dari E8 ke E6
R6. Assignment dari E2 ke E5 "?"
R7. Realization dari E6 ke E4
