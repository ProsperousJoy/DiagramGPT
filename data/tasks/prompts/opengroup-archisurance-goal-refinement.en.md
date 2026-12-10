Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 11 relationships.
Title: Goal Refinement

Elements:
E1. Goal "Reduction of Costs"
E2. Goal "Improve Data Consistency"
E3. Goal "Reduction of Maintenance Costs"
E4. Goal "Reduction of Personnel Costs"
E5. Principle "Single System of Record For Each Data Element"
E6. Principle "Common Use of Applications"
E7. Requirement "CRM Data Should Be Maintained Centrally"
E8. Requirement "Shared Back Office Application for All Products"
E9. Requirement "Support for Policy Administration"
E10. Requirement "Support for Financial Transactions"

Relationships:
R1. Realization from E7 to E5
R2. Influence from E7 to E6
R3. Realization from E5 to E2
R4. Realization from E5 to E3
R5. Influence from E6 to E4
R6. Realization from E6 to E3
R7. Realization from E8 to E6
R8. Aggregation from E8 to E9
R9. Aggregation from E8 to E10
R10. Aggregation from E1 to E3
R11. Aggregation from E1 to E4
