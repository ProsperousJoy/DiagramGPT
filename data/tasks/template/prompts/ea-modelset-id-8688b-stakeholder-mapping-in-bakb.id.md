Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 9 hubungan.
Judul: Stakeholder Mapping in BAKB

Elemen:
E1. BusinessRole "Business Unit"
E2. BusinessRole "Third Party / External Unit"
E3. BusinessObject "Information: Information Concept"
E4. Stakeholder "Stakeholder"
E5. ValueStream "Value Stream"
E6. ValueStream "Value Stream Stage"
E7. Capability "Capability"
E8. Stakeholder "Stakeholder Category"
E9. BusinessObject "Information Concept"

Hubungan:
R1. Composition dari E4 ke E8 "part of"
R2. Association dengan isDirected=true dari E4 ke E1 "belongs to"
R3. Association dengan isDirected=true dari E4 ke E2 "belongs to"
R4. Association dengan isDirected=true dari E4 ke E5 "triggers"
R5. Association dengan isDirected=true dari E4 ke E6 "participates in"
R6. Association dengan isDirected=true dari E4 ke E7 "contributes to"
R7. Association dengan isDirected=true dari E3 ke E4 "represents"
R8. Association dengan isDirected=true dari E7 ke E8 "defines"
R9. Association dengan isDirected=true dari E9 ke E8 "represents"
