Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 33 elemen dan 23 hubungan.
Judul: Car Capability Levels

Elemen:
E1. Grouping "Strategic Capabilities"
E2. Capability "Strategic Management" (di dalam E1)
E3. Grouping "Core Capabilities"
E4. Capability "Tyre Change"
E5. Capability "Tyre Storage"
E6. Capability "Purchase"
E7. Capability "Sales"
E8. Capability "Car Sales" (di dalam E3)
E9. Capability "Used Car Trading" (di dalam E3)
E10. Capability "Gas Station" (di dalam E3)
E11. Capability "Repair Shop" (di dalam E3)
E12. Capability "Tyre Service" (di dalam E3)
E13. Capability "Car Wash" (di dalam E3)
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
E24. Capability "Financial Management" (di dalam E16)
E25. Capability "HR Management" (di dalam E16)
E26. Capability "Customer Relationship Management" (di dalam E16)
E27. Capability "Warehouse Management" (di dalam E16)
E28. Capability "Marketing" (di dalam E16)
E29. Capability "IT Management" (di dalam E16)
E30. Capability "Procurement" (di dalam E16)
E31. ApplicationComponent "Enterprise Resource Planning"
E32. ApplicationComponent "Store Management"
E33. ApplicationComponent "Advertisement Platfrom"

Hubungan:
R1. Composition dari E8 ke E6
R2. Composition dari E8 ke E7
R3. Composition dari E12 ke E4
R4. Composition dari E12 ke E5
R5. Composition dari E5 ke E15
R6. Composition dari E5 ke E14
R7. Realization dari E20 ke E6
R8. Realization dari E21 ke E7
R9. Realization dari E17 ke E7
R10. Realization dari E18 ke E4
R11. Realization dari E19 ke E4
R12. Realization dari E23 ke E15
R13. Realization dari E23 ke E14
R14. Serving dari E33 ke E21
R15. Realization dari E22 ke E7
R16. Serving dari E33 ke E22
R17. Realization dari E33 ke E7
R18. Serving dari E32 ke E23
R19. Serving dari E31 ke E18
R20. Serving dari E31 ke E17
R21. Serving dari E31 ke E22
R22. Realization dari E31 ke E8
R23. Realization dari E31 ke E12
