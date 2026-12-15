Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 26 relationships.
Title: 1. Data Model Hierarchy with Interfaces

Elements:
E1. Grouping "Business Layer"
E2. Label "The Enterprise Data Model is an integrated view of all the data in use by the organization in its day to day operations." (inside E1)
E3. Label "The Conceptual Data Model describes the organization from a business perspective"
E4. BusinessObject "Conceptual Model" (inside E1)
E5. Grouping "Enteprise Layer"
E6. Label "Analyitcal models are focussed on the information use of data"
E7. DataObject "Message Model" (inside E5)
E8. DataObject "Enterprise Logical Model" (inside E5)
E9. DataObject "Analytical Logical Model" (inside E5)
E10. Label "The Message Model is used to describe internal and external facing messages and is equivalent to the canonical model"
E11. DataObject "Enterprise Physical Model" (inside E5)
E12. DataObject "Analytical Physical Model" (inside E5)
E13. Grouping "Application,Layer"
E14. Label "Application models are application specific operational models. The Interface model define interfaces"
E15. DataObject "Interface Model" (inside E13)
E16. DataObject "Application Logical Model" (inside E13)
E17. Label "Datamarts are built for specific business use cases"
E18. Grouping "Implementation Layer"
E19. DataObject "DBMS Specific Enterprise Physical Model" (inside E18)
E20. DataObject "Message Schema Model" (inside E18)
E21. DataObject "Application Physical Model" (inside E18)
E22. DataObject "Datamart Physical Model" (inside E18)
E23. DataObject "Interface Specification" (inside E18)
E24. Artifact "Datamart load script" (inside E18)
E25. Artifact "Payload Schema" (inside E18)
E26. Artifact "Inteface Model" (inside E18)
E27. Artifact "DBMS DDL" (inside E18)
E28. Artifact "DBMS DDL" (inside E18)
E29. Artifact "Datamart DDL" (inside E18)

Relationships:
R1. Realization from E7 to E4 "Transformed from"
R2. Line from E7 to E10
R3. Aggregation from E7 to E20
R4. Realization from E8 to E4 "Transformed from"
R5. Association from E8 to E11 "Transformed into"
R6. Composition from E8 to E16
R7. Line from E8 to E2
R8. Specialization from E9 to E8 "Derived from"
R9. Line from E9 to E6
R10. Association from E12 to E9 "Transformed into"
R11. Line from E4 to E3
R12. Realization from E28 to E19 "Generated from"
R13. Realization from E25 to E20 "Generated from"
R14. Specialization from E19 to E11 "subset of"
R15. Specialization from E22 to E12 "subset of"
R16. Realization from E29 to E22 "Generated from"
R17. Realization from E24 to E12 "Generated from"
R18. Realization from E27 to E21 "Generated from"
R19. Aggregation from E23 to E20
R20. Aggregation from E26 to E25
R21. Realization from E26 to E23
R22. Realization from E16 to E4 "derive"
R23. Association from E16 to E21 "derived"
R24. Association from E15 to E23 "derived"
R25. Realization from E15 to E4 "derive"
R26. Line from E17 to E22
