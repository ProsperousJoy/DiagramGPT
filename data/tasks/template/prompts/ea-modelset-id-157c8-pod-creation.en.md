Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 26 relationships.
Title: pod Creation

Elements:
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

Relationships:
R1. Assignment from E1 to E2
R2. Serving from E4 to E2
R3. Access with accessType=Write from E7 to E8 "create"
R4. Triggering from E7 to E9
R5. Assignment from E6 to E7
R6. Assignment from E6 to E9
R7. Assignment from E6 to E20
R8. Assignment from E6 to E13
R9. Assignment from E6 to E15
R10. Realization from E6 to E5
R11. Triggering from E2 to E7
R12. Triggering from E2 to E3
R13. Specialization from E8 to E10
R14. Triggering from E9 to E12
R15. Assignment from E11 to E12
R16. Triggering from E12 to E13
R17. Specialization from E14 to E10
R18. Access with accessType=Write from E13 to E14 "create"
R19. Triggering from E13 to E15
R20. Triggering from E15 to E16
R21. Assignment from E17 to E16
R22. Triggering from E16 to E18 "start"
R23. Triggering from E16 to E20
R24. Serving from E19 to E16
R25. Access with accessType=Write from E20 to E8 "status"
R26. Assignment from E5 to E3
