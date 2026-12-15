Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 21 relationships.
Title: Landscape view

Elements:
E1. BusinessRole "HQ"
E2. ApplicationComponent "Financial application"
E3. BusinessFunction "Finance"
E4. ApplicationComponent "Customer data management application"
E5. BusinessFunction "Customer relationship management"
E6. BusinessRole "DC Benelux"
E7. ApplicationComponent "Order management application"
E8. BusinessFunction "Commercial"
E9. ApplicationComponent "Shipping application"
E10. ApplicationComponent "Invoicing application"
E11. BusinessFunction "Sales"
E12. ApplicationComponent "DC order management"
E13. BusinessRole "Production center"
E14. ApplicationComponent "Distributors management"
E15. BusinessFunction "Logistics"
E16. ApplicationComponent "ERP"
E17. BusinessFunction "Production"
E18. ApplicationComponent "Distributers invoicing"

Relationships:
R1. Serving from E2 to E1
R2. Serving from E2 to E6
R3. Assignment from E2 to E3
R4. Serving from E4 to E6
R5. Assignment from E4 to E5
R6. Assignment from E7 to E11
R7. Assignment from E7 to E8
R8. Serving from E7 to E6
R9. Serving from E9 to E6
R10. Serving from E9 to E13
R11. Assignment from E9 to E15
R12. Serving from E10 to E6
R13. Assignment from E10 to E8
R14. Assignment from E12 to E11
R15. Serving from E12 to E13
R16. Serving from E14 to E13
R17. Assignment from E14 to E11
R18. Serving from E16 to E13
R19. Assignment from E16 to E17
R20. Assignment from E18 to E11
R21. Serving from E18 to E13
