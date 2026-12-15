Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 11 relationships.
Title: Design Motivation

Elements:
E1. Container "John Notes"
E2. Stakeholder "CIO"
E3. Label "Drivers that could be used by system designers and developers" (inside E1)
E4. Driver "Compliance to Directive"
E5. Stakeholder "Developers"
E6. Stakeholder "Architecture Review Board"
E7. Assessment "Broken Interfaces"
E8. Goal "Developer Engagement"
E9. Outcome "Interface X has been embraced by developers"
E10. Principle "D.2.2.1.1 Design with users"
E11. Principle "D.2.2.1.1.1 Working with the developers who are expected to consume your API to ensure the interface specification meets their needs and addresses any constraints or limitations they may have" (inside E10)
E12. Label "Not convice you would need to define requirements and constraints. ...could bve to much detail" (inside E1)
E13. Requirement "Collect Developer feedback"
E14. Constraint "Must meet industry standards and best practices"

Relationships:
R1. Realization from E13 to E11
R2. Realization from E11 to E8
R3. Realization from E11 to E9
R4. Realization from E9 to E8
R5. Association from E8 to E7
R6. Association from E4 to E8
R7. Association from E4 to E2
R8. Association from E4 to E6
R9. Association from E4 to E5
R10. Association from E7 to E4
R11. Specialization from E14 to E13
