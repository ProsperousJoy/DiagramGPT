Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 2 hubungan.
Judul: Basic Components

Elemen:
E1. TechnologyCollaboration "Kubernetes Cluster"
E2. Grouping "Control Plane Components"
E3. Grouping "Execution Plane Components"
E4. SystemSoftware "kube-scheduler" (di dalam E2)
E5. SystemSoftware "kube-apiserver" (di dalam E2)
E6. SystemSoftware "kubelet" (di dalam E3)
E7. SystemSoftware "kube-proxy" (di dalam E3)
E8. SystemSoftware "kube-controller-manager" (di dalam E2)
E9. SystemSoftware "etcd" (di dalam E2)
E10. SystemSoftware "Container Runtime" (di dalam E3)
E11. SystemSoftware "cloud-controller-manager" (di dalam E2)

Hubungan:
R1. Association dari E1 ke E3
R2. Association dari E1 ke E2
