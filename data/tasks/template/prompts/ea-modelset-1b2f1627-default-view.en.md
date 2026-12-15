Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 14 relationships.
Title: Default View

Elements:
E1. Container "Business Capabilities"
E2. Container "Business Approach"
E3. Container "Business Entities"
E4. Goal "Digital Survey" (inside E1)
E5. BusinessActor "Sales" (inside E3)
E6. BusinessService "Data Collection" (inside E2)
E7. BusinessFunction "Supply Data" (inside E6)
E8. Goal "Gather Member Data" (inside E1)
E9. BusinessActor "Business Office" (inside E3)
E10. BusinessService "Demographic grouping Service" (inside E2)
E11. Goal "Find Demographic Commonalities" (inside E1)
E12. BusinessActor "IT" (inside E3)
E13. Goal "Predict Churning Members" (inside E1)
E14. BusinessService "Churn Prediction Service" (inside E2)
E15. Goal "Churning Members Reachout" (inside E1)
E16. BusinessService "Reachout to 'at risk' members" (inside E2)
E17. BusinessActor "Marketing" (inside E3)

Relationships:
R1. Line from E2 to E1
R2. Realization from E10 to E11
R3. Realization from E14 to E13
R4. Realization from E16 to E15
R5. Realization from E6 to E8
R6. Realization from E6 to E4
R7. Serving from E7 to E10
R8. Serving from E7 to E14
R9. Assignment from E17 to E16
R10. Serving from E5 to E6
R11. Assignment from E12 to E10
R12. Assignment from E12 to E14
R13. Assignment from E12 to E6
R14. Serving from E9 to E6
