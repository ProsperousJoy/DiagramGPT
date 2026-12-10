Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 7 relationships.
Title: Value Stream Realization (Baseline)

Elements:
E1. ValueStream "Acquire Insurance Product"
E2. ValueStream "Develop Products" (inside E1)
E3. ValueStream "Market and Sell Products" (inside E1)
E4. ValueStream "Manage Policies and Claims" (inside E1)
E5. ValueStream "Serve Customers" (inside E1)
E6. AndJunction "Junction (7)"
E7. BusinessProcess "Calculate Insurance Premium"
E8. BusinessProcess "Issue New Policy"
E9. BusinessProcess "Handle Claim"

Relationships:
R1. Realization from E9 to E6
R2. Realization from E6 to E4
R3. Realization from E8 to E6
R4. Flow from E4 to E5
R5. Flow from E2 to E3
R6. Flow from E3 to E4
R7. Realization from E7 to E6
