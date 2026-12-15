Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 33 elements and 23 relationships.
Title: Car Capability Levels

Elements:
E1. Grouping "Strategic Capabilities"
E2. Capability "Strategic Management" (inside E1)
E3. Grouping "Core Capabilities"
E4. Capability "Tyre Change"
E5. Capability "Tyre Storage"
E6. Capability "Purchase"
E7. Capability "Sales"
E8. Capability "Car Sales" (inside E3)
E9. Capability "Used Car Trading" (inside E3)
E10. Capability "Gas Station" (inside E3)
E11. Capability "Repair Shop" (inside E3)
E12. Capability "Tyre Service" (inside E3)
E13. Capability "Car Wash" (inside E3)
E14. Capability "Store Tyres"
E15. Capability "Take out of Stock"
E16. Grouping "Support Capabilities"
E17. BusinessProcess "Make contract"
E18. BusinessProcess "Make appointment"
E19. BusinessProcess "Change Tyres"
E20. BusinessProcess "Buy Cars"
E21. BusinessProcess "Advertise Cars"
E22. BusinessProcess "Make appointment for test drive"
E23. BusinessProcess "Store and retrieve parts"
E24. Capability "Financial Management" (inside E16)
E25. Capability "HR Management" (inside E16)
E26. Capability "Customer Relationship Management" (inside E16)
E27. Capability "Warehouse Management" (inside E16)
E28. Capability "Marketing" (inside E16)
E29. Capability "IT Management" (inside E16)
E30. Capability "Procurement" (inside E16)
E31. ApplicationComponent "Enterprise Resource Planning"
E32. ApplicationComponent "Store Management"
E33. ApplicationComponent "Advertisement Platfrom"

Relationships:
R1. Composition from E8 to E6
R2. Composition from E8 to E7
R3. Composition from E12 to E4
R4. Composition from E12 to E5
R5. Composition from E5 to E15
R6. Composition from E5 to E14
R7. Realization from E20 to E6
R8. Realization from E21 to E7
R9. Realization from E17 to E7
R10. Realization from E18 to E4
R11. Realization from E19 to E4
R12. Realization from E23 to E15
R13. Realization from E23 to E14
R14. Serving from E33 to E21
R15. Realization from E22 to E7
R16. Serving from E33 to E22
R17. Realization from E33 to E7
R18. Serving from E32 to E23
R19. Serving from E31 to E18
R20. Serving from E31 to E17
R21. Serving from E31 to E22
R22. Realization from E31 to E8
R23. Realization from E31 to E12
