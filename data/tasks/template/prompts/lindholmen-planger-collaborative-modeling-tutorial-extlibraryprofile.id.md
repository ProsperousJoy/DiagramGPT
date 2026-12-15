Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 15 elemen dan 19 hubungan.
Judul: ExtLibraryProfile

Elemen:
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

Hubungan:
R1. Extension dengan aggregation=composite dari E2 ke ? "E_Library_Package1"
R2. Generalization dari E1 ke E5
R3. Generalization dari E6 ke E5
R4. Generalization dari E5 ke E4
R5. Generalization dari E7 ke E4
R6. Extension dengan aggregation=composite dari E4 ke ? "E_Item_Class1"
R7. Generalization dari E3 ke E8
R8. Generalization dari E9 ke E8
R9. Generalization dari E10 ke E8
R10. Generalization dari E11 ke E6
R11. Generalization dari E12 ke E6
R12. Association dari E8 ke E11 "person_videoCassete_1"
R13. Generalization dari E5 ke E13
R14. Generalization dari E8 ke E14
R15. Generalization dari E2 ke E14
R16. Extension dengan aggregation=composite dari E8 ke ? "E_Person_Class1"
R17. Association dari E3 ke E12 "writer_bookOnTape_1"
R18. Association dari E8 ke E12 "person_bookOnTape_1"
R19. Extension dengan aggregation=composite dari E15 ke ? "E_Borrows_Dependency1"
