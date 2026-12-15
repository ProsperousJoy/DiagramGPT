Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 18 relationships.
Title: BenefitSponsors View

Elements:
E1. DataObject "Site"
E2. DataObject "organization"
E3. DataObject "OfficeLocation"
E4. DataObject "responsible_party"
E5. DataObject "Inbox"
E6. DataObject "benefit_market"
E7. DataObject "benefit_sponsorship"
E8. DataObject "service_area"
E9. DataObject "benefit_sponsor_catalog"
E10. DataObject "benefit_application"
E11. DataObject "rating_area"
E12. DataObject "benefit_package"
E13. DataObject "sponsored_benefit"
E14. DataObject "reference_product"
E15. DataObject "product_package"
E16. DataObject "SponsorContribution"
E17. DataObject "pricing_determination"

Relationships:
R1. Composition from E10 to E12
R2. Composition from E10 to E9
R3. Composition from E10 to E8
R4. Composition from E10 to E11
R5. Composition from E12 to E13
R6. Composition from E7 to E10
R7. Composition from E7 to E7 "predecessor"
R8. Composition from E7 to E6
R9. Composition from E2 to E4
R10. Composition from E2 to E2
R11. Composition from E4 to E7
R12. Composition from E4 to E3
R13. Composition from E4 to E5
R14. Composition from E13 to E15
R15. Composition from E13 to E17
R16. Composition from E13 to E16
R17. Composition from E13 to E14
R18. Composition from E1 to E2
