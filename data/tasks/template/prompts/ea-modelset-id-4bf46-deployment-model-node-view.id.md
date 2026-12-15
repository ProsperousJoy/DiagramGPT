Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 15 hubungan.
Judul: Deployment Model: Node View

Elemen:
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

Hubungan:
R1. Realization dari E3 ke E9
R2. Realization dari E3 ke E10
R3. Realization dari E3 ke E12
R4. Realization dari E3 ke E13
R5. Realization dari E4 ke E8
R6. Realization dari E4 ke E7
R7. Realization dari E8 ke E14
R8. Realization dari E8 ke E15
R9. Realization dari E8 ke E20
R10. Realization dari E8 ke E18
R11. Realization dari E8 ke E19
R12. Realization dari E8 ke E17
R13. Realization dari E8 ke E11
R14. Realization dari E8 ke E16
R15. Realization dari E5 ke E6
