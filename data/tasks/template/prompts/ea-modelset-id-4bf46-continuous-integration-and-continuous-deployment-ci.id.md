Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 15 hubungan.
Judul: Continuous Integration and Continuous Deployment (CI CD) on OpenShift with Jenkins

Elemen:
E1. SystemSoftware "Container Image Repository"
E2. Grouping "OpenShift Staging Project"
E3. Grouping "OpenShift Development Project"
E4. Grouping "OpenShift Production Project"
E5. ApplicationService "Container Builds" (di dalam E3)
E6. ApplicationService "Jenkins" (di dalam E3)
E7. ApplicationService "Application" (di dalam E4)
E8. Label "Topology You have 3 projects that represent 3 different environments. You build your application once in the development environment and Jenkins deploys that application across the development, staging and production project."
E9. SystemSoftware "Code Repository"
E10. SystemSoftware "Ansible and "oc" client"

Hubungan:
R1. Flow dari E1 ke E3 "Container Pull"
R2. Flow dari E1 ke E2 "Container Pull"
R3. Flow dari E1 ke E4 "Container Pull"
R4. Flow dari E10 ke E9
R5. Flow dari E10 ke E1 "API calls"
R6. Flow dari E10 ke E4 "API calls"
R7. Flow dari E10 ke E2 "API calls"
R8. Flow dari E10 ke E3 "API calls"
R9. Flow dari E9 ke E6
R10. Flow dari E9 ke E5
R11. Flow dari E3 ke E1 "Container Push"
R12. Flow dari E6 ke E1 "API calls"
R13. Flow dari E6 ke E7 "API calls"
R14. Flow dari E6 ke E2 "API calls"
R15. Flow dari E6 ke E4 "API calls"
