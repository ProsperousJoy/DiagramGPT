Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 37 elements and 31 relationships.
Title: Key Interoperability Enablers viewpoint

Elements:
E1. Container "EIF Underlying Principles view"
E2. Assessment "Key Interoperability Enablers"
E3. Principle "EIF Principle" (inside E1)
E4. Assessment "Key Structural IoP Enablers" (inside E2)
E5. Assessment "Key Behavioural IoP Enablers" (inside E2)
E6. Assessment "Key Governance IoP Enablers" (inside E2)
E7. Goal "Achieve Legal Interoperability"
E8. BusinessObject "Shared Legal Framework"
E9. BusinessObject "Legislation Catalogue" (inside E4)
E10. BusinessObject "Legislation on Data Information and Knowledge Exchange" (inside E5)
E11. Contract "Legal Interoperability Agreement" (inside E6)
E12. BusinessCollaboration "Digital Public Service Delivery Model" (inside E5)
E13. Goal "Achieve Organisational Interoperability"
E14. BusinessObject "Shared Governance Framework"
E15. BusinessObject "Digital Public Service Catalogue" (inside E4)
E16. Contract "Organisational Interoperability Agreement" (inside E6)
E17. BusinessInterface "Digital Public Service Delivery" (inside E5)
E18. DataObject "Data Mapping Catalogue" (inside E4)
E19. DataObject "Virtual DataSet" (inside E5)
E20. Goal "Achieve Semantic Interoperability"
E21. DataObject "Shared Knowledge Base"
E22. Contract "Semantic Interoperability Agreement" (inside E6)
E23. DataObject "Ontologies Catalogue" (inside E4)
E24. DataObject "Distributed Ledger" (inside E5)
E25. DataObject "Data Set Catalogue" (inside E4)
E26. Representation "Open Data" (inside E5)
E27. Goal "Achieve Technical Interoperability"
E28. ApplicationComponent "Shared Platform" (inside E2)
E29. ApplicationService "Software Component Discovery and Catalogue Service" (inside E4)
E30. ApplicationInterface "Machine to Machine Interface" (inside E5)
E31. Contract "Technical Interoperability Agreement" (inside E6)
E32. ApplicationInterface "Human Interface" (inside E5)
E33. ApplicationService "API Discovery and Catalogue Service" (inside E4)
E34. ApplicationService "Data Exchange Service" (inside E5)
E35. ApplicationService "Service Discovery and Registry Service" (inside E4)
E36. ApplicationService "UX Management Service" (inside E5)
E37. ApplicationService "Digital Workplace Service" (inside E5)

Relationships:
R1. Realization from E3 to E7
R2. Realization from E3 to E13
R3. Realization from E3 to E20
R4. Realization from E3 to E27
R5. Association from E31 to E28
R6. Association from E19 to E21
R7. Association from E24 to E21
R8. Association from E26 to E21
R9. Association from E12 to E14
R10. Serving from E17 to E12
R11. Association from E17 to E14
R12. Realization from E28 to E27
R13. Realization from E28 to E29
R14. Realization from E28 to E33
R15. Realization from E28 to E35
R16. Realization from E28 to E30
R17. Realization from E28 to E32
R18. Realization from E28 to E36
R19. Realization from E28 to E37
R20. Realization from E21 to E20
R21. Association from E21 to E22
R22. Aggregation from E21 to E18
R23. Aggregation from E21 to E23
R24. Aggregation from E21 to E25
R25. Realization from E14 to E13
R26. Composition from E14 to E16
R27. Composition from E14 to E15
R28. Realization from E8 to E7
R29. Aggregation from E8 to E9
R30. Aggregation from E8 to E10
R31. Aggregation from E8 to E11
