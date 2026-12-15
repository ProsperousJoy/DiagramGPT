Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 3 relationships.
Title: Grid Model Aggregation

Elements:
E1. DataObject "Grid Scenario"
E2. DataObject "Grid Model Assembly"
E3. Label "Can assembly include the solved powerflow output?"
E4. DataObject "Grid Physical Model"
E5. DataObject "Equipment Dynamics Model"
E6. Label "Need to clarify meanings and relationships among the Grid Dynamics Model data objects. How best to organize types of Grid Dynamics Model? Maybe rotating vs inverter-based vs load vs protection? Does AEMO have Special Protection Schemes that need sub-cycle models? Only need to identify ones that matter for AEMO gaps, but we should be clear on their relationships."
E7. DataObject "Equipment and Connectivity Model" (inside E4)
E8. DataObject "Short Circuit Model" (inside E4)
E9. DataObject "Grid Measurements and Limits" (inside E4)
E10. DataObject "Synchronous Generator Dynamics Models" (inside E5)
E11. DataObject "Inverter-Based Resource Dynamics Model" (inside E5)
E12. DataObject "Grid-Following IBR Dynamics Model" (inside E11)
E13. DataObject "Granular RES Models" (inside E5)
E14. Label "Does CIM have a profile for RAS/SPS?"
E15. DataObject "Grid-Forming IBR Dynamics Models" (inside E11)

Relationships:
R1. Composition from E2 to E1
R2. Composition from E2 to E5
R3. Composition from E2 to E4
