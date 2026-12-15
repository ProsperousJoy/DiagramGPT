Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 31 elemen dan 17 hubungan.
Judul: Component Model: Cloud Native Applications

Elemen:
E1. Container "Container"
E2. Label "Cloud Native or 12/15 Factor Applications"
E3. ApplicationComponent "Custom Application" (di dalam E1)
E4. ApplicationComponent "Mobile Client"
E5. Container "Data Store"
E6. Label "Common types of caches are application level (memory grid) or database level (data virtualization) caches."
E7. Container "Container"
E8. Container "Container"
E9. ApplicationComponent "Cache" (di dalam E7)
E10. ApplicationComponent "Workflow" (di dalam E8)
E11. Label "Databases usually store operational or reference data. If storing reference data, this would be a master data."
E12. Container "Container"
E13. ApplicationComponent "Web Client"
E14. ApplicationComponent "Client Application" (di dalam E12)
E15. Container "Container"
E16. Container "Container"
E17. ApplicationComponent "Rule Engine" (di dalam E15)
E18. ApplicationComponent "Database" (di dalam E16)
E19. Container "Container"
E20. Label "Common types of database are relational or NoSQL databases."
E21. ApplicationComponent "3rd Party Application"
E22. ApplicationComponent "API Management"
E23. Container "Container"
E24. Container "Container"
E25. ApplicationComponent "Application Integration" (di dalam E23)
E26. ApplicationComponent "Messaging" (di dalam E24)
E27. Label "Common types of messaging are queue based or log based messaging."
E28. Label "All stateful information is stored in cache or database"
E29. ApplicationComponent "Single Sign On"
E30. Container "Container"
E31. ApplicationComponent "Big Data" (di dalam E30)

Hubungan:
R1. Serving dari E25 ke E22
R2. Serving dari E25 ke E14
R3. Serving dari E22 ke E21
R4. Serving dari E17 ke E14
R5. Serving dari E17 ke E22
R6. Serving dari E10 ke E14
R7. Serving dari E10 ke E22
R8. Serving dari E14 ke E4
R9. Serving dari E14 ke E13
R10. Serving dari E3 ke E14
R11. Serving dari E3 ke E22
R12. Line dari E18 ke E20
R13. Line dari E18 ke E11
R14. Line dari E26 ke E27
R15. Line dari E9 ke E6
R16. Serving dari E31 ke E22
R17. Serving dari E31 ke E14
