Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 11 relationships.
Title: Cluster Structure

Elements:
E1. TechnologyCollaboration "Kubernetes Cluster"
E2. TechnologyCollaboration "Control Plane"
E3. TechnologyCollaboration "Execution Plane"
E4. TechnologyCollaboration "Persistent Store"
E5. Device "Generic K8s Node"
E6. Label "Persistent Store" (inside E4)
E7. SystemSoftware "kubelet" (inside E5)
E8. SystemSoftware "Container Runtime" (inside E5)
E9. SystemSoftware "containerd"
E10. Label "Container Runtime" (inside E8)
E11. SystemSoftware "kubectl" (inside E5)
E12. SystemSoftware "Network Add-On" (inside E5)
E13. SystemSoftware "weave-net"
E14. SystemSoftware "kubeadm" (inside E5)
E15. SystemSoftware "kube-proxy" (inside E5)
E16. SystemSoftware "etcd"
E17. Device "Control Plane Node"
E18. Device "Worker Node"
E19. SystemSoftware "kube-scheduler" (inside E17)
E20. SystemSoftware "kube-apiserver" (inside E17)
E21. SystemSoftware "kube-controller-manager" (inside E17)

Relationships:
R1. Composition from E1 to E2
R2. Composition from E1 to E3
R3. Aggregation from E2 to E17 "1+"
R4. Aggregation from E2 to E4
R5. Aggregation from E3 to E18 "1+"
R6. Specialization from E18 to E5
R7. Assignment from E17 to E16 "?"
R8. Specialization from E17 to E5
R9. Serving from E16 to E4
R10. Realization from E9 to E8
R11. Realization from E13 to E12
