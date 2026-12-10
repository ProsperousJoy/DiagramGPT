Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 22 relationships.
Title: 2.7.14 Product Metamodel Package Depicting Capability Engablement of Entitlement

Elements:
E1. Label (no label)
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
E16. Label (no label)

Relationships:
R1. Aggregation from E8 to E9 "contains"
R2. Association with isDirected=true from E8 to E2
R3. Aggregation from E8 to E4 "contains"
R4. Association from E8 to E11 "relies on"
R5. Association from E8 to E13
R6. Aggregation from E14 to E14 "bundles"
R7. Specialization from E14 to E14 "generalizes"
R8. Association from E14 to E14 "is similar to"
R9. Association from E14 to E14 "is complementary to"
R10. Serving from E14 to E8 "0..1"
R11. Aggregation from E15 to E14 "is part of"
R12. Specialization from E15 to E8
R13. Association with isDirected=true from E12 to E8 "owns"
R14. Association from E10 to E9 "enables"
R15. Association with isDirected=true from E10 to E2
R16. Specialization from E2 to E4 "specializes"
R17. Association from E5 to E8 "enables"
R18. Association from E5 to E4 "enables"
R19. Association from E3 to E4 "values"
R20. Influence from E7 to E6 "fits"
R21. Aggregation from E7 to E3 "aggregates"
R22. Association from E7 to E8 "values/delivers"
