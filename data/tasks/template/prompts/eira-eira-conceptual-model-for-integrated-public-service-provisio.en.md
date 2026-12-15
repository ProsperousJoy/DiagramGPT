Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 8 relationships.
Title: Conceptual Model for Integrated Public Service Provisioning viewpoint

Elements:
E1. Grouping "Integrated Public Service Governance"
E2. Grouping "Organisational Functional Content" (inside E1)
E3. Principle "Security and privacy" (inside E1)
E4. BusinessInterface "Digital Public Service Delivery" (inside E2)
E5. Capability "Digital Business Capability" (inside E2)
E6. BusinessService "Digital Public Service" (inside E2)
E7. Assessment "Key Interoperability Enablers" (inside E1)
E8. Grouping "Coordination for Integrated Service Delivery" (inside E1)
E9. ApplicationService "Orchestration Service" (inside E8)
E10. Grouping "External Information Sources and Services" (inside E1)
E11. Grouping "Internal Information Sources and Services" (inside E1)
E12. Grouping "Information sources" (inside E11)
E13. Grouping "Services" (inside E10)
E14. DataObject "Data" (inside E12)
E15. ApplicationService "Digital Solution Service" (inside E13)

Relationships:
R1. Realization from E6 to E5
R2. Flow from E6 to E8
R3. Aggregation from E6 to E6
R4. Assignment from E4 to E6
R5. Association from E8 to E10
R6. Association from E8 to E11
R7. Association from E7 to E8
R8. Association from E7 to E2
