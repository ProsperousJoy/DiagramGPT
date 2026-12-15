Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 2 relationships.
Title: Basic Components

Elements:
E1. TechnologyCollaboration "Kubernetes Cluster"
E2. Grouping "Control Plane Components"
E3. Grouping "Execution Plane Components"
E4. SystemSoftware "kube-scheduler" (inside E2)
E5. SystemSoftware "kube-apiserver" (inside E2)
E6. SystemSoftware "kubelet" (inside E3)
E7. SystemSoftware "kube-proxy" (inside E3)
E8. SystemSoftware "kube-controller-manager" (inside E2)
E9. SystemSoftware "etcd" (inside E2)
E10. SystemSoftware "Container Runtime" (inside E3)
E11. SystemSoftware "cloud-controller-manager" (inside E2)

Relationships:
R1. Association from E1 to E3
R2. Association from E1 to E2
