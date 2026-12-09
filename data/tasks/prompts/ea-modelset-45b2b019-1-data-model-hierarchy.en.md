Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 21 relationships.
Title: 1. Data Model Hierarchy

Elements:
E1. Grouping "Business Layer"
E2. Label "The Enterprise Data Model is an integrated view of all the data in use by the organization in its day to day operations." (inside E1)
E3. Label "The Conceptual Data Model describes the organization from a business perspective"
E4. BusinessObject "Conceptual Model" (inside E1)
E5. Grouping "Enteprise Layer"
E6. DataObject "Message Model" (inside E5)
E7. DataObject "Enterprise Logical Model" (inside E5)
E8. DataObject "Analytical Logical Model" (inside E5)
E9. Label "Analyitcal models are focussed on the information use of data"
E10. Label "The Message Model is used to describe internal and external facing messages and is equivalent to the canonical model"
E11. DataObject "Enterprise Physical Model" (inside E5)
E12. DataObject "Analytical Physical Model" (inside E5)
E13. Grouping "Application,Layer"
E14. Label "Application models are application specific operational models."
E15. DataObject "Application Logical Model" (inside E13)
E16. Label "Datamarts are built for specific business use cases"
E17. Grouping "Implementation Layer"
E18. DataObject "DBMS Specific Enterprise Physical Model" (inside E17)
E19. DataObject "Message Schema Model" (inside E17)
E20. DataObject "Application Physical Model" (inside E17)
E21. DataObject "Datamart Physical Model" (inside E17)
E22. Artifact "Datamart DDL" (inside E17)
E23. Artifact "Datamart load script" (inside E17)
E24. Artifact "Payload Schema" (inside E17)
E25. Artifact "DBMS DDL" (inside E17)
E26. Artifact "DBMS DDL" (inside E17)

Relationships:
R1. Realization from E6 to E4 "Transformed from"
R2. Line from E6 to E10
R3. Aggregation from E6 to E19
R4. Realization from E7 to E4 "Transformed from"
R5. Association from E7 to E11 "Transformed into"
R6. Composition from E7 to E15
R7. Line from E7 to E2
R8. Specialization from E8 to E7 "Derived from"
R9. Line from E8 to E9
R10. Association from E12 to E8 "Transformed into"
R11. Line from E4 to E3
R12. Realization from E26 to E18 "Generated from"
R13. Realization from E24 to E19 "Generated from"
R14. Specialization from E18 to E11 "subset of"
R15. Specialization from E21 to E12 "subset of"
R16. Realization from E22 to E21 "Generated from"
R17. Realization from E23 to E12 "Generated from"
R18. Realization from E25 to E20 "Generated from"
R19. Realization from E15 to E4 "derive"
R20. Association from E15 to E20 "derived"
R21. Line from E16 to E21
