Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 9 relationships.
Title: Stakeholder Mapping in BAKB

Elements:
E1. BusinessRole "Business Unit"
E2. BusinessRole "Third Party / External Unit"
E3. BusinessObject "Information: Information Concept"
E4. Stakeholder "Stakeholder"
E5. ValueStream "Value Stream"
E6. ValueStream "Value Stream Stage"
E7. Capability "Capability"
E8. Stakeholder "Stakeholder Category"
E9. BusinessObject "Information Concept"

Relationships:
R1. Composition from E4 to E8 "part of"
R2. Association with isDirected=true from E4 to E1 "belongs to"
R3. Association with isDirected=true from E4 to E2 "belongs to"
R4. Association with isDirected=true from E4 to E5 "triggers"
R5. Association with isDirected=true from E4 to E6 "participates in"
R6. Association with isDirected=true from E4 to E7 "contributes to"
R7. Association with isDirected=true from E3 to E4 "represents"
R8. Association with isDirected=true from E7 to E8 "defines"
R9. Association with isDirected=true from E9 to E8 "represents"
