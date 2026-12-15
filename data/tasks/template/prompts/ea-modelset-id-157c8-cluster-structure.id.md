Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 11 hubungan.
Judul: Cluster Structure

Elemen:
E1. TechnologyCollaboration "Kubernetes Cluster"
E2. TechnologyCollaboration "Control Plane"
E3. TechnologyCollaboration "Execution Plane"
E4. TechnologyCollaboration "Persistent Store"
E5. Device "Generic K8s Node"
E6. Label "Persistent Store" (di dalam E4)
E7. SystemSoftware "kubelet" (di dalam E5)
E8. SystemSoftware "Container Runtime" (di dalam E5)
E9. SystemSoftware "containerd"
E10. Label "Container Runtime" (di dalam E8)
E11. SystemSoftware "kubectl" (di dalam E5)
E12. SystemSoftware "Network Add-On" (di dalam E5)
E13. SystemSoftware "weave-net"
E14. SystemSoftware "kubeadm" (di dalam E5)
E15. SystemSoftware "kube-proxy" (di dalam E5)
E16. SystemSoftware "etcd"
E17. Device "Control Plane Node"
E18. Device "Worker Node"
E19. SystemSoftware "kube-scheduler" (di dalam E17)
E20. SystemSoftware "kube-apiserver" (di dalam E17)
E21. SystemSoftware "kube-controller-manager" (di dalam E17)

Hubungan:
R1. Composition dari E1 ke E2
R2. Composition dari E1 ke E3
R3. Aggregation dari E2 ke E17 "1+"
R4. Aggregation dari E2 ke E4
R5. Aggregation dari E3 ke E18 "1+"
R6. Specialization dari E18 ke E5
R7. Assignment dari E17 ke E16 "?"
R8. Specialization dari E17 ke E5
R9. Serving dari E16 ke E4
R10. Realization dari E9 ke E8
R11. Realization dari E13 ke E12
