Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 13 hubungan.
Judul: Deployment Model: RH OpenShift 3.x + RH Virtualization + RH Storage

Elemen:
E1. Label "Deployed as a virtual machine."
E2. Label "Deployed as a container."
E3. Label "Ansible used to remotely manage."
E4. Container "Red Hat OpenShift + Red Hat Virtualization + Red Hat Storage"
E5. Container "Physical Server"
E6. TechnologyService "Containers" (di dalam E5)
E7. Product "Red Hat OpenShift Container Storage" (di dalam E4)
E8. TechnologyService "Red Hat OpenShift Master (Kubenetes)" (di dalam E5)
E9. TechnologyService "Red Hat OpenShift Container Storage (File, Block, Object)" (di dalam E5)
E10. TechnologyService "Red Hat OpenShift Infrastructure (Router, Registry, EFK, Metrics)" (di dalam E5)
E11. TechnologyService "Container based Application" (di dalam E5)
E12. TechnologyService "Virtual Machine" (di dalam E5)
E13. Product "Red Hat OpenShift" (di dalam E4)
E14. Product "Red Hat Storage" (di dalam E4)
E15. TechnologyService "Red Hat OpenShift Master Node" (di dalam E5)
E16. TechnologyService "Red Hat OpenShift Infrastructure Node" (di dalam E5)
E17. TechnologyService "Red Hat Storage" (di dalam E5)
E18. TechnologyService "Red Hat OpenShift Application Node" (di dalam E5)
E19. TechnologyService "Virtual Machine based Application" (di dalam E5)
E20. TechnologyService "Red Hat Virtualization Manager" (di dalam E5)
E21. Product "Red Hat Virtualization" (di dalam E4)
E22. TechnologyService "Red Hat Virtualization Hypervisior (RHVEM)" (di dalam E5)
E23. Label "Items to address: Software provisioning, Software Distribution, Patch Management, Asset Inventory, Service Desk, Infrastructure Monitoring, Log Aggregication"

Hubungan:
R1. Line dari E7 ke E2
R2. Line dari E1 ke E13
R3. Line dari E1 ke E14
R4. Flow dari E22 ke E15
R5. Flow dari E22 ke E16
R6. Flow dari E22 ke E17
R7. Flow dari E22 ke E18
R8. Flow dari E22 ke E20
R9. Flow dari E22 ke E19
R10. Flow dari E15 ke E8
R11. Flow dari E16 ke E9
R12. Flow dari E16 ke E10
R13. Flow dari E18 ke E11
