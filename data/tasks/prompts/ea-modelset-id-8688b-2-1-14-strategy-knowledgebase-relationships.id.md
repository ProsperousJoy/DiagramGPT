Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 9 hubungan.
Judul: 2.1.14 Strategy Knowledgebase Relationships

Elemen:
E1. Label (tanpa label)
E2. Label (tanpa label)
E3. ValueStream "Business Strategy"
E4. Goal "Goal"
E5. ValueStream "Value Stream"
E6. Goal "Objective"
E7. Capability "Business Capability"
E8. CourseOfAction "Change"
E9. CourseOfAction "Course of Action"

Hubungan:
R1. Association dengan isDirected=true dari E6 ke E4 "achieves"
R2. Association dengan isDirected=true dari E6 ke E8 "rationale for"
R3. Association dengan isDirected=true dari E6 ke E7 "targets"
R4. Association dengan isDirected=true dari E6 ke E5 "targets"
R5. Association dengan isDirected=true dari E3 ke E4 "incorporates"
R6. Association dengan isDirected=true dari E3 ke E6 "achieves"
R7. Association dengan isDirected=true dari E9 ke E6 "needs"
R8. Realization dari E9 ke E6 "realizes"
R9. Association dengan isDirected=true dari E8 ke E7 "affects"
