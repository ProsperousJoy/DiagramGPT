Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 21 hubungan.
Judul: Columbia

Elemen:
E1. BusinessObject "Party Relationship"
E2. BusinessObject "Party role"
E3. BusinessObject "Event"
E4. BusinessObject "Evidence"
E5. BusinessObject "Case"
E6. BusinessObject "CaseEvents"
E7. BusinessObject "Official Document"
E8. BusinessObject "Party"
E9. BusinessObject "DocketEntry"
E10. BusinessObject "Missing Person Case"
E11. BusinessObject "Military action"
E12. BusinessObject "Eyewitness"
E13. BusinessObject "Arrest"
E14. BusinessObject "adress role"
E15. BusinessObject "Location"
E16. BusinessObject "eventlocation"
E17. BusinessObject "Person"
E18. BusinessObject "Organization"
E19. BusinessObject "Household"
E20. BusinessObject "Address Location"
E21. BusinessObject "Physical Location"

Hubungan:
R1. Association dari E8 ke E1
R2. Association dari E8 ke E2
R3. Association dari E8 ke E14
R4. Specialization dari E18 ke E8
R5. Specialization dari E19 ke E8
R6. Specialization dari E17 ke E8
R7. Association dari E3 ke E6
R8. Association dari E3 ke E4
R9. Association dari E2 ke E3
R10. Association dari E14 ke E15
R11. Specialization dari E11 ke E3
R12. Specialization dari E12 ke E4
R13. Specialization dari E7 ke E4
R14. Association dari E16 ke E15
R15. Association dari E16 ke E3
R16. Specialization dari E10 ke E5
R17. Association dari E5 ke E2
R18. Association dari E6 ke E5
R19. Specialization dari E20 ke E15
R20. Specialization dari E21 ke E15
R21. Specialization dari E13 ke E3
