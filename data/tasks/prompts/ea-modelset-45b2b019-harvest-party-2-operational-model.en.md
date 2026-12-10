Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 8 relationships.
Title: Harvest Party - 2. Operational Model

Elements:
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

Relationships:
R1. Specialization from E9 to E5
R2. Specialization from E7 to E4
R3. Association from E4 to E5
R4. Association from E4 to E2
R5. Association from E4 to E3
R6. Specialization from E6 to E4
R7. Specialization from E8 to E4
R8. Specialization from E10 to E5
