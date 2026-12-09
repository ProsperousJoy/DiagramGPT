Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 18 hubungan.
Judul: BenefitSponsors View

Elemen:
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

Hubungan:
R1. Composition dari E10 ke E12
R2. Composition dari E10 ke E9
R3. Composition dari E10 ke E8
R4. Composition dari E10 ke E11
R5. Composition dari E12 ke E13
R6. Composition dari E7 ke E10
R7. Composition dari E7 ke E7 "predecessor"
R8. Composition dari E7 ke E6
R9. Composition dari E2 ke E4
R10. Composition dari E2 ke E2
R11. Composition dari E4 ke E7
R12. Composition dari E4 ke E3
R13. Composition dari E4 ke E5
R14. Composition dari E13 ke E15
R15. Composition dari E13 ke E17
R16. Composition dari E13 ke E16
R17. Composition dari E13 ke E14
R18. Composition dari E1 ke E2
