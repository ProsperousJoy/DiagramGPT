Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 15 relationships.
Title: Continuous Integration and Continuous Deployment (CI CD) on OpenShift with Jenkins

Elements:
E1. SystemSoftware "Container Image Repository"
E2. Grouping "OpenShift Staging Project"
E3. Grouping "OpenShift Development Project"
E4. Grouping "OpenShift Production Project"
E5. ApplicationService "Container Builds" (inside E3)
E6. ApplicationService "Jenkins" (inside E3)
E7. ApplicationService "Application" (inside E4)
E8. Label "Topology You have 3 projects that represent 3 different environments. You build your application once in the development environment and Jenkins deploys that application across the development, staging and production project."
E9. SystemSoftware "Code Repository"
E10. SystemSoftware "Ansible and "oc" client"

Relationships:
R1. Flow from E1 to E3 "Container Pull"
R2. Flow from E1 to E2 "Container Pull"
R3. Flow from E1 to E4 "Container Pull"
R4. Flow from E10 to E9
R5. Flow from E10 to E1 "API calls"
R6. Flow from E10 to E4 "API calls"
R7. Flow from E10 to E2 "API calls"
R8. Flow from E10 to E3 "API calls"
R9. Flow from E9 to E6
R10. Flow from E9 to E5
R11. Flow from E3 to E1 "Container Push"
R12. Flow from E6 to E1 "API calls"
R13. Flow from E6 to E7 "API calls"
R14. Flow from E6 to E2 "API calls"
R15. Flow from E6 to E4 "API calls"
