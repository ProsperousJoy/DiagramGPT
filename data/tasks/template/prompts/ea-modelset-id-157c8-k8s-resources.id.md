Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 17 hubungan.
Judul: K8s Resources

Elemen:
E1. Artifact "K8s Resource"
E2. Grouping "Virtual Resource"
E3. TechnologyCollaboration "Persistent Store"
E4. Artifact "K8s Object"
E5. Artifact "kind"
E6. Artifact "metadata"
E7. Constraint "Primary Key"
E8. Artifact "namespace" (di dalam E6)
E9. Artifact "name" (di dalam E6)
E10. Artifact "uid" (di dalam E6)
E11. Constraint "UUID"
E12. TechnologyProcess "Operation"
E13. Artifact "ConfigMap"
E14. Artifact "Controlled Object"
E15. Artifact "data" (di dalam E13)
E16. TechnologyProcess "SubjectAccessReview"
E17. Artifact "binarydata" (di dalam E13)
E18. Artifact "spec" (di dalam E14)
E19. Artifact "status" (di dalam E14)
E20. Artifact "Pod"
E21. Artifact "ReplicaSet"
E22. Artifact "Deployment"

Hubungan:
R1. Specialization dari E4 ke E1
R2. Composition dari E4 ke E5
R3. Composition dari E4 ke E6
R4. Specialization dari E2 ke E1
R5. Specialization dari E12 ke E2
R6. Specialization dari E16 ke E12
R7. Assignment dari E3 ke E4 "[]"
R8. Specialization dari E14 ke E4
R9. Specialization dari E13 ke E4
R10. Specialization dari E20 ke E14
R11. Specialization dari E21 ke E14
R12. Aggregation dari E21 ke E20
R13. Specialization dari E22 ke E14
R14. Aggregation dari E22 ke E21
R15. Association dari E8 ke E7
R16. Association dari E9 ke E7
R17. Association dari E10 ke E11
