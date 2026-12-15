Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 14 hubungan.
Judul: Controllers

Elemen:
E1. Artifact "Controlled Object"
E2. Artifact "spec" (di dalam E1)
E3. Artifact "status" (di dalam E1)
E4. TechnologyProcess "Control loop"
E5. Node "Controller"
E6. ApplicationComponent "controllermanager.go"
E7. Grouping "Core control loops"
E8. Artifact "Deployment"
E9. TechnologyService "Rolling update"
E10. Node "deployment" (di dalam E7)
E11. Artifact "ReplicaSet"
E12. Node "replicaset" (di dalam E7)
E13. TechnologyService "Maintain a stable set of replica pods"
E14. Artifact "Pod"
E15. SystemSoftware "kube-controller-manager"
E16. SystemSoftware "kube-scheduler"

Hubungan:
R1. Aggregation dari E11 ke E14
R2. Assignment dari E16 ke E14
R3. Access dengan accessType=ReadWrite dari E4 ke E3
R4. Access dengan accessType=Read dari E4 ke E2
R5. Assignment dari E5 ke E4
R6. Aggregation dari E8 ke E11
R7. Association dari E7 ke E6 "NewControllerInitializers()"
R8. Specialization dari E10 ke E5
R9. Realization dari E10 ke E9
R10. Assignment dari E10 ke E8
R11. Assignment dari E12 ke E11
R12. Specialization dari E12 ke E5
R13. Realization dari E12 ke E13
R14. Assignment dari E15 ke E7
