Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 11 hubungan.
Judul: Afficheur

Elemen:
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

Hubungan:
R1. Generalization dari E6 ke E3
R2. Generalization dari E5 ke E7
R3. Generalization dari E8 ke E3
R4. Generalization dari E3 ke E2
R5. Association dengan aggregation=composite dari E7 ke E1
R6. Association dengan aggregation=composite dari E1 ke E2
R7. Generalization dari E4 ke E7
R8. Generalization dari E9 ke E7
R9. Association dengan aggregation=shared dari E9 ke E7
R10. Generalization dari E7 ke E1
R11. Association dengan aggregation=composite dari E9 ke E10
