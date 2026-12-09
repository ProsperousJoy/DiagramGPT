Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 8 hubungan.
Judul: Harvest Party - 2. Operational Model

Elemen:
E1. BusinessObject "Location"
E2. BusinessObject "Party Relationship"
E3. BusinessObject "Address"
E4. BusinessObject "Party"
E5. BusinessObject "Party role"
E6. BusinessObject "Person"
E7. BusinessObject "Organization"
E8. BusinessObject "Household"
E9. BusinessObject "Family member"
E10. BusinessObject "Missing person"

Hubungan:
R1. Specialization dari E9 ke E5
R2. Specialization dari E7 ke E4
R3. Association dari E4 ke E5
R4. Association dari E4 ke E2
R5. Association dari E4 ke E3
R6. Specialization dari E6 ke E4
R7. Specialization dari E8 ke E4
R8. Specialization dari E10 ke E5
