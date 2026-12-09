Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 9 relationships.
Title: Deployment Model: Data Center View OCP 3.x Detail with Web Traffic (Phase 1)

Elements:
E1. Container "Remote Data Center"
E2. Container "Disaster Data Center"
E3. Node "Red Hat Satellite Server" (inside E1)
E4. Container "AWS Availaiblity Zone A"
E5. Node "OCP Load Balancer"
E6. Device "Bastion Host" (inside E4)
E7. Container "AWS Availability Zone A"
E8. Container "AWS Availability Zone B"
E9. Container "AWS Availability Zone C"
E10. Node "OCP Master Node 1" (inside E7)
E11. Node "OCP Infra Node 1" (inside E7)
E12. Node "OCP Master Node 2" (inside E8)
E13. Node "OCP Infra Node 2" (inside E8)
E14. Node "OCP Master Node 3" (inside E9)
E15. Node "OCP Infra Node 3" (inside E9)
E16. Node "OCP Application Node B1" (inside E8)
E17. Node "OCP Application Node B2" (inside E8)
E18. Node "OCP Application Node A1" (inside E7)
E19. Node "OCP Application Node A2" (inside E7)
E20. Node "OCP Application Node C1" (inside E9)
E21. Node "OCP Application Node C2" (inside E9)
E22. Node "AWS EBS and S3 Storage for Zone B"
E23. Node "AWS EBS and S3 Storage for Zone A"
E24. Node "EFS Container Storage for Zone A"
E25. Node "EFS Container Storage for Zone B"
E26. Node "AWS EBS and S3 Storage for Zone C"
E27. Node "EFS Container Storage for Zone C"

Relationships:
R1. Flow from E15 to E20
R2. Flow from E15 to E21
R3. Flow from E11 to E18
R4. Flow from E11 to E19
R5. Flow from E13 to E16
R6. Flow from E13 to E17
R7. Flow from E5 to E11
R8. Flow from E5 to E13
R9. Flow from E5 to E15
