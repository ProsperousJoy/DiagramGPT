Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 11 hubungan.
Judul: Deployment Model: Disaster Recovery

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
E17. TechnologyProcess "Data: Backup and store scripts as needed"
E18. TechnologyService "3rd Party Storage"
E19. Label "Architecture: We use the OCP AWS Reference Architecture as the template to build the OCP clusters. We have 2 OCP clusters (one in AWS Region 1 and another in AWS Region 2) and 2 Red Hat CNS clusters (one in AWS Region 1 and another in AWS Region 2) and Ansible Tower. Problem: You need to move 3 items to recover an OCP environment. You need compute/projects, networking and storage. Answer: Backup all the project files and project data from the 1st OCP cluster and then restore that in the 2nd OCP cluster."

Hubungan:
R1. Flow dari E12 ke E13
R2. Flow dari E12 ke E17
R3. Flow dari E13 ke E14
R4. Flow dari E1 ke E11
R5. Flow dari E1 ke E12
R6. Flow dari E1 ke E14
R7. Flow dari E1 ke E15
R8. Flow dari E1 ke E16
R9. Flow dari E17 ke E14
R10. Flow dari E17 ke E18
R11. Flow dari E18 ke E14
