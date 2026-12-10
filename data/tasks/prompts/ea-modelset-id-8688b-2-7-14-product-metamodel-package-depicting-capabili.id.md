Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 22 hubungan.
Judul: 2.7.14 Product Metamodel Package Depicting Capability Engablement of Entitlement

Elemen:
E1. Label (tanpa label)
E2. BusinessObject "Information: Information Concept"
E3. ValueStream "Value: Value Items"
E4. BusinessObject "Foundations: ObjectConcept"
E5. Capability "Capability: Capability"
E6. Stakeholder "Stakeholder:: Customer Segment"
E7. ValueStream "Value: Value Proposition"
E8. Product "Product Concept"
E9. Product "Product Entitlement"
E10. Capability "Capability: Capability Instance"
E11. ValueStream "Value: Value Stream Stage"
E12. BusinessRole "Organization: Business Unit"
E13. Product "BACM_Model:: ProductMap"
E14. Product "Product"
E15. Product "Product Line"
E16. Label (tanpa label)

Hubungan:
R1. Aggregation dari E8 ke E9 "contains"
R2. Association dengan isDirected=true dari E8 ke E2
R3. Aggregation dari E8 ke E4 "contains"
R4. Association dari E8 ke E11 "relies on"
R5. Association dari E8 ke E13
R6. Aggregation dari E14 ke E14 "bundles"
R7. Specialization dari E14 ke E14 "generalizes"
R8. Association dari E14 ke E14 "is similar to"
R9. Association dari E14 ke E14 "is complementary to"
R10. Serving dari E14 ke E8 "0..1"
R11. Aggregation dari E15 ke E14 "is part of"
R12. Specialization dari E15 ke E8
R13. Association dengan isDirected=true dari E12 ke E8 "owns"
R14. Association dari E10 ke E9 "enables"
R15. Association dengan isDirected=true dari E10 ke E2
R16. Specialization dari E2 ke E4 "specializes"
R17. Association dari E5 ke E8 "enables"
R18. Association dari E5 ke E4 "enables"
R19. Association dari E3 ke E4 "values"
R20. Influence dari E7 ke E6 "fits"
R21. Aggregation dari E7 ke E3 "aggregates"
R22. Association dari E7 ke E8 "values/delivers"
