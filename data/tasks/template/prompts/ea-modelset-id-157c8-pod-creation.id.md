Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 26 hubungan.
Judul: pod Creation

Elemen:
E1. BusinessActor "User"
E2. BusinessProcess "Send Pod Request"
E3. ApplicationService "CRUD + watch"
E4. SystemSoftware "kubectl"
E5. ApplicationInterface "HTTP API"
E6. SystemSoftware "kube-apiserver"
E7. TechnologyProcess "Validate & process Pod request"
E8. Artifact "Pod"
E9. TechnologyEvent "Pod resource version changed"
E10. Artifact "K8s Object"
E11. SystemSoftware "kube-scheduler"
E12. TechnologyProcess "Bind Pod"
E13. TechnologyProcess "Save Binding"
E14. Artifact "Binding"
E15. TechnologyEvent "Binding resource version changed"
E16. TechnologyProcess "Start Pod"
E17. SystemSoftware "kubelet"
E18. Node "pod"
E19. SystemSoftware "Container Runtime"
E20. TechnologyProcess "Update Pod status"

Hubungan:
R1. Assignment dari E1 ke E2
R2. Serving dari E4 ke E2
R3. Access dengan accessType=Write dari E7 ke E8 "create"
R4. Triggering dari E7 ke E9
R5. Assignment dari E6 ke E7
R6. Assignment dari E6 ke E9
R7. Assignment dari E6 ke E20
R8. Assignment dari E6 ke E13
R9. Assignment dari E6 ke E15
R10. Realization dari E6 ke E5
R11. Triggering dari E2 ke E7
R12. Triggering dari E2 ke E3
R13. Specialization dari E8 ke E10
R14. Triggering dari E9 ke E12
R15. Assignment dari E11 ke E12
R16. Triggering dari E12 ke E13
R17. Specialization dari E14 ke E10
R18. Access dengan accessType=Write dari E13 ke E14 "create"
R19. Triggering dari E13 ke E15
R20. Triggering dari E15 ke E16
R21. Assignment dari E17 ke E16
R22. Triggering dari E16 ke E18 "start"
R23. Triggering dari E16 ke E20
R24. Serving dari E19 ke E16
R25. Access dengan accessType=Write dari E20 ke E8 "status"
R26. Assignment dari E5 ke E3
