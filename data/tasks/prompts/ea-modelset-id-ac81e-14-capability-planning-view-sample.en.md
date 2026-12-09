Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 13 relationships.
Title: 14 Capability Planning View - Sample

Elements:
E1. Label "Capability Planning View - Sample"
E2. CourseOfAction "Digital Strategy"
E3. Label "Updated at 2021/04/12"
E4. Capability "Digital Customer Management"
E5. Grouping "Digital Customer Management Capability"
E6. BusinessService "Electronic Services" (inside E5)
E7. BusinessService "Self-Service" (inside E5)
E8. BusinessService "Customer Service" (inside E5)
E9. BusinessProcess "Business Process" (inside E5)
E10. BusinessProcess "Customer Service" (inside E5)
E11. Resource "Customer Support"
E12. BusinessActor "Customer Service Team" (inside E5)
E13. Grouping "Customer-Facing Applications" (inside E5)
E14. Resource "Customer-Facing Applications"
E15. ApplicationComponent "Portal Application" (inside E13)
E16. ApplicationComponent "ERP Application" (inside E13)
E17. ApplicationComponent "CRM Application" (inside E13)

Relationships:
R1. Realization from E4 to E2
R2. Realization from E5 to E4
R3. Realization from E9 to E6
R4. Realization from E9 to E7
R5. Realization from E10 to E8
R6. Assignment from E12 to E10
R7. Realization from E12 to E11
R8. Serving from E17 to E10
R9. Serving from E16 to E9
R10. Serving from E15 to E9
R11. Realization from E15 to E14
R12. Assignment from E11 to E4
R13. Assignment from E14 to E4
