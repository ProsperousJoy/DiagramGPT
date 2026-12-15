Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 9 relationships.
Title: Deployment Model: Disaster Recovery using Red Hat Container Ready Storage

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
E17. TechnologyService "Red Hat Container Ready Storage" (inside E5)
E18. TechnologyService "Red Hat Container Ready Storage (copy)" (inside E7)
E19. TechnologyProcess "Storage: RH CNS to replicate container images, volumes and persistent volumes in near real time"
E20. TechnologyService "Red Hat Container Ready Storage (copy)" (inside E8)
E21. TechnologyService "Red Hat Container Ready Storage (copy)" (inside E9)
E22. TechnologyService "Red Hat Container Ready Storage (copy)" (inside E10)
E23. Label "Architecture: We use the OCP AWS Reference Architecture as the template to build the OCP clusters. We have 2 OCP clusters (one in AWS Region 1 and another in AWS Region 2) and 2 Red Hat CNS clusters (one in AWS Region 1 and another in AWS Region 2) and Ansible Tower. Problem: You need to move 3 items to recover an OCP environment. You need compute/projects, networking and storage. Answer: First we need to enable replication of storage. We can use RH CRS to geo-replicate container images, volumes and PVs to the 2nd OCP cluster. Next we export compute by using OCP day 2 scripts to export all the OCP project details and then use the OCP day 2 scripts to import the project into the OCP cluster in AWS Region 2. Finally for networking we use manual or Ansible to switch the load balancer to point to AWS Region 2. Steps 1 and 2 can be done on a periodic basis before the disaster recovery event."

Relationships:
R1. Flow from E12 to E13
R2. Flow from E18 to E19
R3. Flow from E13 to E14
R4. Flow from E19 to E20
R5. Flow from E1 to E11
R6. Flow from E1 to E12
R7. Flow from E1 to E14
R8. Flow from E1 to E15
R9. Flow from E1 to E16
