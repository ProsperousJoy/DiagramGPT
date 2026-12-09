Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 9 hubungan.
Judul: Domain Modelling 2

Elemen:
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

Hubungan:
R1. Composition dari E4 ke E6
R2. Composition dari E4 ke E7
R3. Specialization dari E7 ke E4
R4. Specialization dari E6 ke E4
R5. Access dengan accessType=ReadWrite dari E10 ke E9
R6. Access dengan accessType=ReadWrite dari E10 ke E11
R7. Line dari E3 ke E2
R8. Line dari E5 ke E4
R9. Line dari E8 ke E10
