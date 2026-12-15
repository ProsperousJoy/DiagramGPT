Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 14 relationships.
Title: Controllers

Elements:
E1. Artifact "Controlled Object"
E2. Artifact "spec" (inside E1)
E3. Artifact "status" (inside E1)
E4. TechnologyProcess "Control loop"
E5. Node "Controller"
E6. ApplicationComponent "controllermanager.go"
E7. Grouping "Core control loops"
E8. Artifact "Deployment"
E9. TechnologyService "Rolling update"
E10. Node "deployment" (inside E7)
E11. Artifact "ReplicaSet"
E12. Node "replicaset" (inside E7)
E13. TechnologyService "Maintain a stable set of replica pods"
E14. Artifact "Pod"
E15. SystemSoftware "kube-controller-manager"
E16. SystemSoftware "kube-scheduler"

Relationships:
R1. Aggregation from E11 to E14
R2. Assignment from E16 to E14
R3. Access with accessType=ReadWrite from E4 to E3
R4. Access with accessType=Read from E4 to E2
R5. Assignment from E5 to E4
R6. Aggregation from E8 to E11
R7. Association from E7 to E6 "NewControllerInitializers()"
R8. Specialization from E10 to E5
R9. Realization from E10 to E9
R10. Assignment from E10 to E8
R11. Assignment from E12 to E11
R12. Specialization from E12 to E5
R13. Realization from E12 to E13
R14. Assignment from E15 to E7
