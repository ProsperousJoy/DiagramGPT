Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 13 hubungan.
Judul: The Kubernetes API

Elemen:
E1. TechnologyCollaboration "Persistent Store"
E2. SystemSoftware "kube-apiserver"
E3. ApplicationFunction "Requests Validattion"
E4. ApplicationInterface "HTTP API"
E5. Principle "hub-and-spoke"
E6. ApplicationService "CRUD + watch"
E7. Artifact "K8s Resource"
E8. Label "K8s Resources" (di dalam E7)
E9. BusinessActor "User"
E10. SystemSoftware "kube-proxy"
E11. SystemSoftware "kube-controller-manager"
E12. BusinessActor "External Software"
E13. SystemSoftware "kube-scheduler"
E14. SystemSoftware "kubelet"

Hubungan:
R1. Realization dari E2 ke E4
R2. Realization dari E2 ke E3
R3. Flow dari E2 ke E1
R4. Assignment dari E4 ke E6
R5. Realization dari E4 ke E5
R6. Association dari E6 ke E7
R7. Serving dari E6 ke E9
R8. Serving dari E6 ke E10
R9. Serving dari E6 ke E13
R10. Serving dari E6 ke E11
R11. Serving dari E6 ke E14
R12. Serving dari E6 ke E12
R13. Flow dari E1 ke E2
