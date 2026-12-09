Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 18 relationships.
Title: Requirements Realization Diagram

Elements:
E1. Requirement "Shared Back Office Application for All Products"
E2. Requirement "Support for Policy Administration"
E3. Requirement "Support for Financial Transactions"
E4. Requirement "CRM Data Should Be Maintained Centrally"
E5. BusinessProcess "Issue New Policy"
E6. BusinessProcess "Handle Claim"
E7. ApplicationService "Policy Administration Services"
E8. ApplicationService "Financial Services"
E9. ApplicationService "CRM Data Access"
E10. ApplicationComponent "ArchiSurance Back Office Suite"
E11. ApplicationComponent "General CRM System"
E12. Device "ArchiSurance General-Purpose Server Cluster"
E13. Device "ArchiSurance Back-Up Server Cluster"
E14. Device "FO General-Purpose Server"
E15. Artifact "Back Office Suite Implementation"
E16. Artifact "CRM System Implementation"

Relationships:
R1. Realization from E10 to E8
R2. Realization from E10 to E7
R3. Realization from E16 to E11
R4. Realization from E15 to E10
R5. Realization from E11 to E9
R6. Serving from E7 to E6
R7. Realization from E7 to E2
R8. Serving from E7 to E5
R9. Assignment from E14 to E16
R10. Serving from E8 to E6
R11. Realization from E8 to E3
R12. Assignment from E12 to E15
R13. Assignment from E13 to E15
R14. Aggregation from E1 to E2
R15. Aggregation from E1 to E3
R16. Serving from E9 to E6
R17. Serving from E9 to E10
R18. Realization from E9 to E4
