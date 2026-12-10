Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 17 relationships.
Title: K8s Resources

Elements:
E1. Artifact "K8s Resource"
E2. Grouping "Virtual Resource"
E3. TechnologyCollaboration "Persistent Store"
E4. Artifact "K8s Object"
E5. Artifact "kind"
E6. Artifact "metadata"
E7. Constraint "Primary Key"
E8. Artifact "namespace" (inside E6)
E9. Artifact "name" (inside E6)
E10. Artifact "uid" (inside E6)
E11. Constraint "UUID"
E12. TechnologyProcess "Operation"
E13. Artifact "ConfigMap"
E14. Artifact "Controlled Object"
E15. Artifact "data" (inside E13)
E16. TechnologyProcess "SubjectAccessReview"
E17. Artifact "binarydata" (inside E13)
E18. Artifact "spec" (inside E14)
E19. Artifact "status" (inside E14)
E20. Artifact "Pod"
E21. Artifact "ReplicaSet"
E22. Artifact "Deployment"

Relationships:
R1. Specialization from E4 to E1
R2. Composition from E4 to E5
R3. Composition from E4 to E6
R4. Specialization from E2 to E1
R5. Specialization from E12 to E2
R6. Specialization from E16 to E12
R7. Assignment from E3 to E4 "[]"
R8. Specialization from E14 to E4
R9. Specialization from E13 to E4
R10. Specialization from E20 to E14
R11. Specialization from E21 to E14
R12. Aggregation from E21 to E20
R13. Specialization from E22 to E14
R14. Aggregation from E22 to E21
R15. Association from E8 to E7
R16. Association from E9 to E7
R17. Association from E10 to E11
