Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 13 relationships.
Title: Deployment Model: RH OpenShift 3.x + RH Virtualization + RH Storage

Elements:
E1. Label "Deployed as a virtual machine."
E2. Label "Deployed as a container."
E3. Label "Ansible used to remotely manage."
E4. Container "Red Hat OpenShift + Red Hat Virtualization + Red Hat Storage"
E5. Container "Physical Server"
E6. TechnologyService "Containers" (inside E5)
E7. Product "Red Hat OpenShift Container Storage" (inside E4)
E8. TechnologyService "Red Hat OpenShift Master (Kubenetes)" (inside E5)
E9. TechnologyService "Red Hat OpenShift Container Storage (File, Block, Object)" (inside E5)
E10. TechnologyService "Red Hat OpenShift Infrastructure (Router, Registry, EFK, Metrics)" (inside E5)
E11. TechnologyService "Container based Application" (inside E5)
E12. TechnologyService "Virtual Machine" (inside E5)
E13. Product "Red Hat OpenShift" (inside E4)
E14. Product "Red Hat Storage" (inside E4)
E15. TechnologyService "Red Hat OpenShift Master Node" (inside E5)
E16. TechnologyService "Red Hat OpenShift Infrastructure Node" (inside E5)
E17. TechnologyService "Red Hat Storage" (inside E5)
E18. TechnologyService "Red Hat OpenShift Application Node" (inside E5)
E19. TechnologyService "Virtual Machine based Application" (inside E5)
E20. TechnologyService "Red Hat Virtualization Manager" (inside E5)
E21. Product "Red Hat Virtualization" (inside E4)
E22. TechnologyService "Red Hat Virtualization Hypervisior (RHVEM)" (inside E5)
E23. Label "Items to address: Software provisioning, Software Distribution, Patch Management, Asset Inventory, Service Desk, Infrastructure Monitoring, Log Aggregication"

Relationships:
R1. Line from E7 to E2
R2. Line from E1 to E13
R3. Line from E1 to E14
R4. Flow from E22 to E15
R5. Flow from E22 to E16
R6. Flow from E22 to E17
R7. Flow from E22 to E18
R8. Flow from E22 to E20
R9. Flow from E22 to E19
R10. Flow from E15 to E8
R11. Flow from E16 to E9
R12. Flow from E16 to E10
R13. Flow from E18 to E11
