Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 9 hubungan.
Judul: Deployment Model: Disaster Recovery using Red Hat Container Ready Storage

Elemen:
E1. TechnologyService "AWS Elastic Load Balancer"
E2. Container "AWS Region 1"
E3. Container "AWS Region 2"
E4. TechnologyProcess "Networking: Ansible scripts as needed"
E5. Container "AWS Availability Zone A" (di dalam E2)
E6. Container "AWS Availability Zone B" (di dalam E2)
E7. Container "AWS Availability Zone C" (di dalam E2)
E8. Container "AWS Availability Zone A" (di dalam E3)
E9. Container "AWS Availability Zone B" (di dalam E3)
E10. Container "AWS Availability Zone C" (di dalam E3)
E11. TechnologyService "Red Hat OpenShift" (di dalam E5)
E12. TechnologyService "Red Hat OpenShift" (di dalam E7)
E13. TechnologyProcess "Compute: OCP Day 2 Scripts as needed"
E14. TechnologyService "Red Hat OpenShift" (di dalam E8)
E15. TechnologyService "Red Hat OpenShift" (di dalam E9)
E16. TechnologyService "Red Hat OpenShift" (di dalam E10)
E17. TechnologyService "Red Hat Container Ready Storage" (di dalam E5)
E18. TechnologyService "Red Hat Container Ready Storage (copy)" (di dalam E7)
E19. TechnologyProcess "Storage: RH CNS to replicate container images, volumes and persistent volumes in near real time"
E20. TechnologyService "Red Hat Container Ready Storage (copy)" (di dalam E8)
E21. TechnologyService "Red Hat Container Ready Storage (copy)" (di dalam E9)
E22. TechnologyService "Red Hat Container Ready Storage (copy)" (di dalam E10)
E23. Label "Architecture: We use the OCP AWS Reference Architecture as the template to build the OCP clusters. We have 2 OCP clusters (one in AWS Region 1 and another in AWS Region 2) and 2 Red Hat CNS clusters (one in AWS Region 1 and another in AWS Region 2) and Ansible Tower. Problem: You need to move 3 items to recover an OCP environment. You need compute/projects, networking and storage. Answer: First we need to enable replication of storage. We can use RH CRS to geo-replicate container images, volumes and PVs to the 2nd OCP cluster. Next we export compute by using OCP day 2 scripts to export all the OCP project details and then use the OCP day 2 scripts to import the project into the OCP cluster in AWS Region 2. Finally for networking we use manual or Ansible to switch the load balancer to point to AWS Region 2. Steps 1 and 2 can be done on a periodic basis before the disaster recovery event."

Hubungan:
R1. Flow dari E12 ke E13
R2. Flow dari E18 ke E19
R3. Flow dari E13 ke E14
R4. Flow dari E19 ke E20
R5. Flow dari E1 ke E11
R6. Flow dari E1 ke E12
R7. Flow dari E1 ke E14
R8. Flow dari E1 ke E15
R9. Flow dari E1 ke E16
