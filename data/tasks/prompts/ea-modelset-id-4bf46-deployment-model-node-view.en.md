Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 15 relationships.
Title: Deployment Model: Node View

Elements:
E1. Node "Management Node 1"
E2. Node "Storage Node"
E3. Node "OCP Master Node 1"
E4. Node "OCP Application Node C1"
E5. Node "Registry Node 1"
E6. ApplicationComponent "Docker Registry"
E7. ApplicationComponent "Kublet"
E8. ApplicationComponent "Docker"
E9. ApplicationComponent "API and Authentication"
E10. ApplicationComponent "Data Store"
E11. ApplicationComponent "Single Sign On"
E12. ApplicationComponent "Scheduler"
E13. ApplicationComponent "Health and Scaling"
E14. ApplicationComponent "3rd Party Software"
E15. ApplicationComponent "Red Hat Middleware"
E16. ApplicationComponent "Load Balancer"
E17. ApplicationComponent "GIT Source Control"
E18. ApplicationComponent "Jenkins"
E19. ApplicationComponent "EFK Logging"
E20. ApplicationComponent "Red Hat Software Collections"

Relationships:
R1. Realization from E3 to E9
R2. Realization from E3 to E10
R3. Realization from E3 to E12
R4. Realization from E3 to E13
R5. Realization from E4 to E8
R6. Realization from E4 to E7
R7. Realization from E8 to E14
R8. Realization from E8 to E15
R9. Realization from E8 to E20
R10. Realization from E8 to E18
R11. Realization from E8 to E19
R12. Realization from E8 to E17
R13. Realization from E8 to E11
R14. Realization from E8 to E16
R15. Realization from E5 to E6
