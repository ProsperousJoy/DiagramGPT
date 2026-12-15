Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: Columbia - Party

Elemen:
E1. Label "The conceptual representation of a Party - a person or organization that plays a role in a missing person case. A party may play different roles."
E2. Label "A party may play different roles in a case, such as reporter, the missing person."
E3. BusinessObject "Party Relationship"
E4. Label "A party is a legal entity such as a person, organization or household. Parties are related via the party relationship."
E5. BusinessObject "Party role"
E6. BusinessObject "Party"
E7. BusinessObject "Family member"
E8. BusinessObject "Missing person"
E9. BusinessObject "Person"
E10. BusinessObject "Organization"
E11. BusinessObject "Household"
E12. Label "Sub-type or Specialization. Person is a type of Party. Or: a party is a person, organization or household."

Hubungan:
R1. Association dari E6 ke E3
R2. Association dari E6 ke E5
R3. Line dari E6 ke E4
R4. Specialization dari E10 ke E6
R5. Specialization dari E11 ke E6
R6. Line dari R5 ke E12
R7. Specialization dari E9 ke E6
R8. Line dari E5 ke E2
R9. Specialization dari E8 ke E5
R10. Specialization dari E7 ke E5
