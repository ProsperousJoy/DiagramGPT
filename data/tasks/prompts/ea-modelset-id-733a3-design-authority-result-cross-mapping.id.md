Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 8 hubungan.
Judul: Design Authority Result Cross Mapping

Elemen:
E1. Label (tanpa label)
E2. Label (tanpa label)
E3. ApplicationComponent "Application Component 2"
E4. ApplicationComponent "Application Component 3"
E5. Outcome "Outcome - DA Meeting Result - PPM ID - 20210527"
E6. Assessment "Assessment - DA Review Criteria (1)"
E7. Assessment "Assessment - DA Review Criteria (2)"
E8. WorkPackage "Work Package - PPM ID - Project Name"
E9. Outcome "Outcome - DA Meeting Result - PPM ID - 20211220"

Hubungan:
R1. Association dari E5 ke E8
R2. Association dari E6 ke E5
R3. Association dari E6 ke E9
R4. Association dari E7 ke E5
R5. Association dari E7 ke E9
R6. Realization dari E8 ke E3 "Implement"
R7. Realization dari E8 ke E4 "Decommission"
R8. Association dari E9 ke E8
