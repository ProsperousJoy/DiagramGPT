Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 13 relationships.
Title: The Kubernetes API

Elements:
E1. TechnologyCollaboration "Persistent Store"
E2. SystemSoftware "kube-apiserver"
E3. ApplicationFunction "Requests Validattion"
E4. ApplicationInterface "HTTP API"
E5. Principle "hub-and-spoke"
E6. ApplicationService "CRUD + watch"
E7. Artifact "K8s Resource"
E8. Label "K8s Resources" (inside E7)
E9. BusinessActor "User"
E10. SystemSoftware "kube-proxy"
E11. SystemSoftware "kube-controller-manager"
E12. BusinessActor "External Software"
E13. SystemSoftware "kube-scheduler"
E14. SystemSoftware "kubelet"

Relationships:
R1. Realization from E2 to E4
R2. Realization from E2 to E3
R3. Flow from E2 to E1
R4. Assignment from E4 to E6
R5. Realization from E4 to E5
R6. Association from E6 to E7
R7. Serving from E6 to E9
R8. Serving from E6 to E10
R9. Serving from E6 to E13
R10. Serving from E6 to E11
R11. Serving from E6 to E14
R12. Serving from E6 to E12
R13. Flow from E1 to E2
