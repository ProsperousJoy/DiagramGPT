Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 11 relationships.
Title: Deployment Model: Disaster Recovery

Elements:
E1. TechnologyService "AWS Elastic Load Balancer"
E2. Container "AWS Region 1"
E3. Container "AWS Region 2"
E4. TechnologyProcess "Networking: Ansible scripts as needed"
E5. Container "AWS Availability Zone A" (inside E2)
E6. Container "AWS Availability Zone B" (inside E2)
E7. Container "AWS Availability Zone C" (inside E2)
E8. Container "AWS Availability Zone A" (inside E3)
E9. Container "AWS Availability Zone B" (inside E3)
E10. Container "AWS Availability Zone C" (inside E3)
E11. TechnologyService "Red Hat OpenShift" (inside E5)
E12. TechnologyService "Red Hat OpenShift" (inside E7)
E13. TechnologyProcess "Compute: OCP Day 2 Scripts as needed"
E14. TechnologyService "Red Hat OpenShift" (inside E8)
E15. TechnologyService "Red Hat OpenShift" (inside E9)
E16. TechnologyService "Red Hat OpenShift" (inside E10)
E17. TechnologyProcess "Data: Backup and store scripts as needed"
E18. TechnologyService "3rd Party Storage"
E19. Label "Architecture: We use the OCP AWS Reference Architecture as the template to build the OCP clusters. We have 2 OCP clusters (one in AWS Region 1 and another in AWS Region 2) and 2 Red Hat CNS clusters (one in AWS Region 1 and another in AWS Region 2) and Ansible Tower. Problem: You need to move 3 items to recover an OCP environment. You need compute/projects, networking and storage. Answer: Backup all the project files and project data from the 1st OCP cluster and then restore that in the 2nd OCP cluster."

Relationships:
R1. Flow from E12 to E13
R2. Flow from E12 to E17
R3. Flow from E13 to E14
R4. Flow from E1 to E11
R5. Flow from E1 to E12
R6. Flow from E1 to E14
R7. Flow from E1 to E15
R8. Flow from E1 to E16
R9. Flow from E17 to E14
R10. Flow from E17 to E18
R11. Flow from E18 to E14
