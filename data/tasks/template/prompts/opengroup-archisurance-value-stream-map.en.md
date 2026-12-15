Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 9 relationships.
Title: Value Stream Map

Elements:
E1. Value "High-Quality Insurance Product with Attractive Price"
E2. Value "Well-Targeted Products For The Millennials Market Segment"
E3. Value "Fast and Easy Handling of New Policies and Insurance Claims"
E4. Value "High Customer Intimacy Based on Detailed Customer Data"
E5. Stakeholder "Customer"
E6. ValueStream "Acquire Insurance Product"
E7. ValueStream "Develop Products" (inside E6)
E8. ValueStream "Market and Sell Products" (inside E6)
E9. ValueStream "Manage Policies and Claims" (inside E6)
E10. ValueStream "Serve Customers" (inside E6)
E11. Outcome "Attractive Insurance Offering"

Relationships:
R1. Flow from E9 to E10
R2. Influence from E9 to E3
R3. Flow from E7 to E8
R4. Influence from E7 to E1
R5. Flow from E8 to E9
R6. Influence from E8 to E2
R7. Influence from E10 to E11
R8. Influence from E10 to E4
R9. Association from E11 to E5
