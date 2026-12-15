Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 9 relationships.
Title: Documentation structure

Elements:
E1. Location "Github: ampersandtarski"
E2. Node "AmpersandTarski.github.io" (inside E1)
E3. Node "Ampersand" (inside E1)
E4. Node "prototype" (inside E1)
E5. Node "TheToolsWeUse" (inside E1)
E6. Product "./docs" (inside E4)
E7. Product "./" (inside E5)
E8. BusinessObject "sidebar.js" (inside E2)
E9. BusinessObject "sidebar.js (ampersand)" (inside E3)
E10. BusinessObject "sidebar.js (prototype)" (inside E4)
E11. BusinessObject "sidebar.js (the-tools-we-use)" (inside E5)
E12. DataObject ".md file" (inside E3)

Relationships:
R1. Association from E11 to E8 "sub"
R2. Aggregation from E7 to E11
R3. Association from E10 to E8 "sub"
R4. Aggregation from E6 to E10
R5. Association from E9 to E8 "sub"
R6. Association from E9 to E12 "mentions"
R7. Aggregation from E6 to E9
R8. Aggregation from E6 to E12
R9. Aggregation from E7 to E8
