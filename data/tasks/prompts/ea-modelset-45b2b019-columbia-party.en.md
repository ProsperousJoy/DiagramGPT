Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: Columbia - Party

Elements:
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

Relationships:
R1. Association from E6 to E3
R2. Association from E6 to E5
R3. Line from E6 to E4
R4. Specialization from E10 to E6
R5. Specialization from E11 to E6
R6. Line from R5 to E12
R7. Specialization from E9 to E6
R8. Line from E5 to E2
R9. Specialization from E8 to E5
R10. Specialization from E7 to E5
