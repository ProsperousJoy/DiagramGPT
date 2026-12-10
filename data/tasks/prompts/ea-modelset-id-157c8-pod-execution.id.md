Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 15 hubungan.
Judul: pod Execution

Elemen:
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

Hubungan:
R1. Flow dari E2 ke E4 "Pod Bindings"
R2. Assignment dari E7 ke E10 "[]"
R3. Flow dari E7 ke E4 "Node/Pods Status"
R4. Assignment dari E10 ke E11 "1+"
R5. Assignment dari E11 ke E12
R6. Assignment dari E8 ke E11
R7. Serving dari E8 ke E7
R8. Serving dari E9 ke E10
R9. Serving dari E6 ke E9
R10. Assignment dari E5 ke E8
R11. Assignment dari E5 ke E6
R12. Assignment dari E5 ke E7
R13. Assignment dari E1 ke E2
R14. Flow dari E4 ke E7
R15. Flow dari E4 ke E3
