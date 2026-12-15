Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 8 elemen dan 10 hubungan.
Judul: ContextClassDiagram

Elemen:
E1. Class "Context"
E2. Class "Person"
E3. Class "Project"
E4. Class "Organization"
E5. Class "Stakeholder"
E6. Class "ClassificationTerm"
E7. Class "People"
E8. Class "ClassificationSystem"

Hubungan:
R1. Generalization dari E4 ke E5
R2. Generalization dari E2 ke E5
R3. Association dengan aggregation=composite dari E4 ke E4
R4. Association dari E4 ke E2
R5. Association dengan aggregation=composite dari E1 ke E3 "Projects_in_Context"
R6. Association dari E5 ke E3
R7. Association dengan aggregation=composite dari E1 ke E4 "Organizations_in_context"
R8. Association dengan aggregation=composite dari E1 ke E6 "ClassificationTerms_in_context"
R9. Association dengan aggregation=composite dari E2 ke E7 "person_people_1"
R10. Association dengan aggregation=composite dari E1 ke E7 "People_in_context"
