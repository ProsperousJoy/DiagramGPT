Draw the following UML diagram in UML XMI. It has 10 elements and 11 relationships.
Title: Afficheur

Elements:
E1. Class "Elément"
E2. Class "LayoutParams"
E3. Class "MarginLayoutParams"
E4. Class "LinearLayout"
E5. Class "RelativeLayout"
E6. Class "LinearLayoutParams"
E7. Class "Afficheur"
E8. Class "RelativeLayoutParams"
E9. Class "ListView"
E10. Class "ListLoader"

Relationships:
R1. Generalization from E6 to E3
R2. Generalization from E5 to E7
R3. Generalization from E8 to E3
R4. Generalization from E3 to E2
R5. Association with aggregation=composite from E7 to E1
R6. Association with aggregation=composite from E1 to E2
R7. Generalization from E4 to E7
R8. Generalization from E9 to E7
R9. Association with aggregation=shared from E9 to E7
R10. Generalization from E7 to E1
R11. Association with aggregation=composite from E9 to E10
