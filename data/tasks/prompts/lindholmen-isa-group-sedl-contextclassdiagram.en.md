Draw the following UML diagram in UML XMI. It has 8 elements and 10 relationships.
Title: ContextClassDiagram

Elements:
E1. Class "Context"
E2. Class "Person"
E3. Class "Project"
E4. Class "Organization"
E5. Class "Stakeholder"
E6. Class "ClassificationTerm"
E7. Class "People"
E8. Class "ClassificationSystem"

Relationships:
R1. Generalization from E4 to E5
R2. Generalization from E2 to E5
R3. Association with aggregation=composite from E4 to E4
R4. Association from E4 to E2
R5. Association with aggregation=composite from E1 to E3 "Projects_in_Context"
R6. Association from E5 to E3
R7. Association with aggregation=composite from E1 to E4 "Organizations_in_context"
R8. Association with aggregation=composite from E1 to E6 "ClassificationTerms_in_context"
R9. Association with aggregation=composite from E2 to E7 "person_people_1"
R10. Association with aggregation=composite from E1 to E7 "People_in_context"
