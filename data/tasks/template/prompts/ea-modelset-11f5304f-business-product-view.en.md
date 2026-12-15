Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 2 relationships.
Title: Business Product View

Elements:
E1. BusinessRole "Customer"
E2. Value "Be Insured"
E3. Container "Travel Insurance"
E4. BusinessService "Insurance Application Service" (inside E3)
E5. BusinessService "Premium Payment Service" (inside E3)
E6. BusinessService "Customer Information Service" (inside E3)
E7. Contract "Travel Insurance Policy" (inside E3)
E8. BusinessService "Claim Registration Service" (inside E3)
E9. BusinessService "Customer data mutation Service" (inside E3)
E10. BusinessService "Claims Payment Service" (inside E3)

Relationships:
R1. Association from E1 to E2
R2. Association from E2 to E5
