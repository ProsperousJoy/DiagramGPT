Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 31 elements and 17 relationships.
Title: Component Model: Cloud Native Applications

Elements:
E1. Container "Container"
E2. Label "Cloud Native or 12/15 Factor Applications"
E3. ApplicationComponent "Custom Application" (inside E1)
E4. ApplicationComponent "Mobile Client"
E5. Container "Data Store"
E6. Label "Common types of caches are application level (memory grid) or database level (data virtualization) caches."
E7. Container "Container"
E8. Container "Container"
E9. ApplicationComponent "Cache" (inside E7)
E10. ApplicationComponent "Workflow" (inside E8)
E11. Label "Databases usually store operational or reference data. If storing reference data, this would be a master data."
E12. Container "Container"
E13. ApplicationComponent "Web Client"
E14. ApplicationComponent "Client Application" (inside E12)
E15. Container "Container"
E16. Container "Container"
E17. ApplicationComponent "Rule Engine" (inside E15)
E18. ApplicationComponent "Database" (inside E16)
E19. Container "Container"
E20. Label "Common types of database are relational or NoSQL databases."
E21. ApplicationComponent "3rd Party Application"
E22. ApplicationComponent "API Management"
E23. Container "Container"
E24. Container "Container"
E25. ApplicationComponent "Application Integration" (inside E23)
E26. ApplicationComponent "Messaging" (inside E24)
E27. Label "Common types of messaging are queue based or log based messaging."
E28. Label "All stateful information is stored in cache or database"
E29. ApplicationComponent "Single Sign On"
E30. Container "Container"
E31. ApplicationComponent "Big Data" (inside E30)

Relationships:
R1. Serving from E25 to E22
R2. Serving from E25 to E14
R3. Serving from E22 to E21
R4. Serving from E17 to E14
R5. Serving from E17 to E22
R6. Serving from E10 to E14
R7. Serving from E10 to E22
R8. Serving from E14 to E4
R9. Serving from E14 to E13
R10. Serving from E3 to E14
R11. Serving from E3 to E22
R12. Line from E18 to E20
R13. Line from E18 to E11
R14. Line from E26 to E27
R15. Line from E9 to E6
R16. Serving from E31 to E22
R17. Serving from E31 to E14
