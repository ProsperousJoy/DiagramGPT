Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 15 relationships.
Title: pod Execution

Elements:
E1. Device "Control Plane Node"
E2. SystemSoftware "kube-scheduler"
E3. TechnologyCollaboration "Persistent Store"
E4. SystemSoftware "kube-apiserver"
E5. Device "Generic K8s Node"
E6. SystemSoftware "kube-proxy"
E7. SystemSoftware "kubelet"
E8. SystemSoftware "Container Runtime"
E9. TechnologyFunction "pods Communication"
E10. Node "pod"
E11. Node "Container"
E12. Artifact "Container Image"
E13. Material "770 px"

Relationships:
R1. Flow from E2 to E4 "Pod Bindings"
R2. Assignment from E7 to E10 "[]"
R3. Flow from E7 to E4 "Node/Pods Status"
R4. Assignment from E10 to E11 "1+"
R5. Assignment from E11 to E12
R6. Assignment from E8 to E11
R7. Serving from E8 to E7
R8. Serving from E9 to E10
R9. Serving from E6 to E9
R10. Assignment from E5 to E8
R11. Assignment from E5 to E6
R12. Assignment from E5 to E7
R13. Assignment from E1 to E2
R14. Flow from E4 to E7
R15. Flow from E4 to E3
