Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 21 relationships.
Title: Columbia

Elements:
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

Relationships:
R1. Association from E8 to E1
R2. Association from E8 to E2
R3. Association from E8 to E14
R4. Specialization from E18 to E8
R5. Specialization from E19 to E8
R6. Specialization from E17 to E8
R7. Association from E3 to E6
R8. Association from E3 to E4
R9. Association from E2 to E3
R10. Association from E14 to E15
R11. Specialization from E11 to E3
R12. Specialization from E12 to E4
R13. Specialization from E7 to E4
R14. Association from E16 to E15
R15. Association from E16 to E3
R16. Specialization from E10 to E5
R17. Association from E5 to E2
R18. Association from E6 to E5
R19. Specialization from E20 to E15
R20. Specialization from E21 to E15
R21. Specialization from E13 to E3
