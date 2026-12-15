Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 9 hubungan.
Judul: Deployment Model: Data Center View OCP 3.x Detail with Web Traffic (Phase 1)

Elemen:
E1. Container "Remote Data Center"
E2. Container "Disaster Data Center"
E3. Node "Red Hat Satellite Server" (di dalam E1)
E4. Container "AWS Availaiblity Zone A"
E5. Node "OCP Load Balancer"
E6. Device "Bastion Host" (di dalam E4)
E7. Container "AWS Availability Zone A"
E8. Container "AWS Availability Zone B"
E9. Container "AWS Availability Zone C"
E10. Node "OCP Master Node 1" (di dalam E7)
E11. Node "OCP Infra Node 1" (di dalam E7)
E12. Node "OCP Master Node 2" (di dalam E8)
E13. Node "OCP Infra Node 2" (di dalam E8)
E14. Node "OCP Master Node 3" (di dalam E9)
E15. Node "OCP Infra Node 3" (di dalam E9)
E16. Node "OCP Application Node B1" (di dalam E8)
E17. Node "OCP Application Node B2" (di dalam E8)
E18. Node "OCP Application Node A1" (di dalam E7)
E19. Node "OCP Application Node A2" (di dalam E7)
E20. Node "OCP Application Node C1" (di dalam E9)
E21. Node "OCP Application Node C2" (di dalam E9)
E22. Node "AWS EBS and S3 Storage for Zone B"
E23. Node "AWS EBS and S3 Storage for Zone A"
E24. Node "EFS Container Storage for Zone A"
E25. Node "EFS Container Storage for Zone B"
E26. Node "AWS EBS and S3 Storage for Zone C"
E27. Node "EFS Container Storage for Zone C"

Hubungan:
R1. Flow dari E15 ke E20
R2. Flow dari E15 ke E21
R3. Flow dari E11 ke E18
R4. Flow dari E11 ke E19
R5. Flow dari E13 ke E16
R6. Flow dari E13 ke E17
R7. Flow dari E5 ke E11
R8. Flow dari E5 ke E13
R9. Flow dari E5 ke E15
