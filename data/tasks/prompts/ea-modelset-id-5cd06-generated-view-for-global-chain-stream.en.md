Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 17 relationships.
Title: Generated View for Global Chain Stream

Elements:
E1. Capability "Supply Chain Orchestration"
E2. Capability "Shipper of Choice Capability"
E3. Capability "Digitization"
E4. BusinessService "Blockchain Business Service"
E5. ApplicationComponent "Enterprise Message System"
E6. ApplicationComponent "Parser Application" (inside E5)
E7. TechnologyService "Core Service"
E8. TechnologyInterface "API"
E9. ApplicationComponent "Portal Application"
E10. Artifact "Primitive Artifact"
E11. TechnologyInterface "ABI"
E12. Node "Master Node"
E13. SystemSoftware "System Layer"
E14. TechnologyService "Platform Capacity Service"
E15. Node "Kubernetes" (inside E13)
E16. CommunicationNetwork "Global Chain Stream"

Relationships:
R1. Association from E16 to E15
R2. Realization from E15 to E14
R3. Aggregation from E12 to E13
R4. Aggregation from E12 to E15
R5. Composition from E12 to E8
R6. Assignment from E12 to E11
R7. Realization from E12 to E7
R8. Serving from E8 to E5
R9. Serving from E14 to E9
R10. Access with accessType=Write from E11 to E10
R11. Realization from E10 to E5
R12. Composition from E5 to E9
R13. Serving from E5 to E4
R14. Serving from E7 to E5
R15. Realization from E4 to E2
R16. Realization from E4 to E1
R17. Realization from E4 to E3
