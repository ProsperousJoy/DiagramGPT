Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 22 relationships.
Title: Exam 2020-06

Elements:
E1. ApplicationInterface (no label)
E2. BusinessInterface (no label)
E3. BusinessRole "Customer"
E4. BusinessService "Payment Service"
E5. Node "local server"
E6. BusinessService "Migrate Address data"
E7. ApplicationComponent "Core Banking System" (inside E5)
E8. BusinessObject "Financial Transaction"
E9. BusinessProcess "Payment"
E10. ApplicationService "data access"
E11. DataObject "Account data" (inside E7)
E12. DataObject "Customer data" (inside E7)
E13. BusinessProcess "Data Migration"
E14. BusinessObject "Business Object"
E15. ApplicationService "Wire Transfer"
E16. ApplicationService "E-Payment"
E17. ApplicationComponent "Master data Management" (inside E5)
E18. BusinessProcess "Business Pocess"
E19. DataObject "Transaction data"
E20. ApplicationComponent "Banking App"
E21. BusinessService "Business Service"
E22. ApplicationInterface "Data access"

Relationships:
R1. Realization from E9 to E4
R2. Serving from E4 to E2
R3. Realization from E7 to E15
R4. Realization from E7 to E16
R5. Serving from E15 to E9
R6. Serving from E16 to E9
R7. Realization from E13 to E6
R8. Serving from E6 to E3
R9. Assignment from E3 to E13
R10. Access with accessType=Write from E9 to E8
R11. Access with accessType=ReadWrite from E7 to E19
R12. Realization from E19 to E8
R13. Access with accessType=Write from E7 to E11
R14. Access with accessType=Write from E7 to E12
R15. Realization from E7 to E10
R16. Serving from E10 to E20
R17. Realization from E7 to E22
R18. Serving from E22 to E20
R19. Realization from E5 to E17
R20. Serving from E2 to E3
R21. Realization from E20 to E1
R22. Realization from E1 to E2
