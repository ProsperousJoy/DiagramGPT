Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 14 relationships.
Title: Benefits Marketplace View

Elements:
E1. Label "Data Model Resource Book - Vol 2"
E2. DataObject "Site"
E3. DataObject "benefit_market"
E4. DataObject "coverage_level_kind (gold, silver, bronze)"
E5. DataObject "coverage_level"
E6. DataObject "benefit_market_catalog"
E7. DataObject "sponsor_market_policy"
E8. DataObject "geographic_service_area"
E9. DataObject "coverage_availability"
E10. DataObject "insurance_product"
E11. DataObject "product_package"
E12. DataObject "coverage_category (health, dental, life)"
E13. DataObject "insurance_rate"
E14. DataObject "pricing_model"
E15. DataObject "contribution_model"

Relationships:
R1. Composition from E3 to E6
R2. Composition from E6 to E11
R3. Composition from E6 to E7
R4. Composition from E12 to E12
R5. Composition from E5 to E4
R6. Composition from E10 to E12
R7. Composition from E11 to E10
R8. Composition from E11 to E14
R9. Composition from E11 to E15
R10. Composition from E9 to E5
R11. Composition from E9 to E8
R12. Composition from E9 to E10
R13. Composition from E13 to E10
R14. Composition from E2 to E3
