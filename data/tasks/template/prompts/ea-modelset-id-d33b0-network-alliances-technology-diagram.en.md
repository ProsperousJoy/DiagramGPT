Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 10 relationships.
Title: Network & Alliances Technology Diagram

Elements:
E1. ApplicationService "Business Intelligence"
E2. ApplicationService "Accounting"
E3. ApplicationFunction "Manage Enterprise Resources"
E4. ApplicationFunction "Manage Business Transactions"
E5. ApplicationFunction "Provide Data Science"
E6. ApplicationFunction "Data Warehousing"
E7. ApplicationFunction "Predictive Analyzing"
E8. ApplicationComponent "Accounting"
E9. ApplicationComponent "Business Intelligence"

Relationships:
R1. Realization from E3 to E2
R2. Realization from E4 to E2
R3. Assignment from E8 to E4
R4. Assignment from E8 to E3
R5. Realization from E5 to E1
R6. Realization from E9 to E7
R7. Realization from E9 to E6
R8. Realization from E9 to E5
R9. Realization from E6 to E1
R10. Realization from E7 to E1
