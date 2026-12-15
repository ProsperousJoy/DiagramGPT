Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 9 relationships.
Title: Domain Modelling 2

Elements:
E1. Label "Different data model implementations for Customer"
E2. DataObject "Customer"
E3. Label "Semantic differences are small - use a single class"
E4. DataObject "Customer"
E5. Label "Semantic differences are profound. Consider the use of composition or sub-typing"
E6. DataObject "Sales Customer"
E7. DataObject "Manufacturing Customer"
E8. Label "For existing systems the semantic differences may be resolved via a transformation function."
E9. DataObject "Sales Customer"
E10. ApplicationFunction "transformation Function"
E11. DataObject "Manufacturing Customer"

Relationships:
R1. Composition from E4 to E6
R2. Composition from E4 to E7
R3. Specialization from E7 to E4
R4. Specialization from E6 to E4
R5. Access with accessType=ReadWrite from E10 to E9
R6. Access with accessType=ReadWrite from E10 to E11
R7. Line from E3 to E2
R8. Line from E5 to E4
R9. Line from E8 to E10
