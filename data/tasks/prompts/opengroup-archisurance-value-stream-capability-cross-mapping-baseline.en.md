Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 33 elements and 15 relationships.
Title: Value Stream - Capability Cross-Mapping (Baseline)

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
E12. AndJunction "Junction (10)"
E13. Capability "Product Management"
E14. Capability "Sales And Distribution"
E15. Capability "Policy and Claim Management"
E16. Capability "Customer Management"
E17. Capability "Distribution Channel Management" (inside E14)
E18. Capability "Product Definition" (inside E13)
E19. Capability "Contract Lifecycle Management" (inside E15)
E20. Capability "Customer Contact Management" (inside E16)
E21. Capability "Product Engineering" (inside E13)
E22. Capability "Sales Execution" (inside E14)
E23. Capability "Contract Administration" (inside E15)
E24. Capability "Service Channel Management" (inside E16)
E25. Capability "Claim Administration" (inside E15)
E26. Capability "Customer Relation Management" (inside E16)
E27. Capability "Marketing"
E28. Capability "Market Development" (inside E27)
E29. Capability "Claim Settlement" (inside E15)
E30. Capability "Customer Data Management" (inside E16)
E31. Capability "Campaign Management" (inside E27)
E32. Capability "Data-Driven Insurance" (inside E15)
E33. Capability "Digital Customer Management" (inside E16)

Relationships:
R1. Flow from E9 to E10
R2. Influence from E9 to E3
R3. Flow from E7 to E8
R4. Influence from E7 to E1
R5. Flow from E8 to E9
R6. Influence from E8 to E2
R7. Influence from E10 to E11
R8. Influence from E10 to E4
R9. Serving from E13 to E7
R10. Serving from E27 to E12
R11. Serving from E14 to E12
R12. Serving from E12 to E8
R13. Serving from E16 to E10
R14. Serving from E15 to E9
R15. Association from E11 to E5
