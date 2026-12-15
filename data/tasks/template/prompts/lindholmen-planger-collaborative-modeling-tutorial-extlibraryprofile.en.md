Draw the following UML diagram in UML XMI. It has 15 elements and 19 relationships.
Title: ExtLibraryProfile

Elements:
E1. Stereotype "Book"
E2. Stereotype "Library"
E3. Stereotype "Writer"
E4. Stereotype "Item"
E5. Stereotype "CirculatingItem"
E6. Stereotype "AudioVisualItem"
E7. Stereotype "Periodical"
E8. Stereotype "Person"
E9. Stereotype "Borrower"
E10. Stereotype "Employee"
E11. Stereotype "VideoCassete"
E12. Stereotype "BookOnTape"
E13. Stereotype "Lendable"
E14. Stereotype "Addressable"
E15. Stereotype "Borrows"

Relationships:
R1. Extension with aggregation=composite from E2 to ? "E_Library_Package1"
R2. Generalization from E1 to E5
R3. Generalization from E6 to E5
R4. Generalization from E5 to E4
R5. Generalization from E7 to E4
R6. Extension with aggregation=composite from E4 to ? "E_Item_Class1"
R7. Generalization from E3 to E8
R8. Generalization from E9 to E8
R9. Generalization from E10 to E8
R10. Generalization from E11 to E6
R11. Generalization from E12 to E6
R12. Association from E8 to E11 "person_videoCassete_1"
R13. Generalization from E5 to E13
R14. Generalization from E8 to E14
R15. Generalization from E2 to E14
R16. Extension with aggregation=composite from E8 to ? "E_Person_Class1"
R17. Association from E3 to E12 "writer_bookOnTape_1"
R18. Association from E8 to E12 "person_bookOnTape_1"
R19. Extension with aggregation=composite from E15 to ? "E_Borrows_Dependency1"
