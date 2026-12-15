Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 30 elements and 28 relationships.
Title: Columbia (copy)

Elements:
E1. Label "A party may play different roles in a case, such as reporter, the missing person."
E2. Label "A case is the central object of the model"
E3. BusinessObject "Party role"
E4. BusinessObject "Event"
E5. BusinessObject "Military action"
E6. BusinessObject "Party Relationship"
E7. BusinessObject "Case"
E8. BusinessObject "Arrest"
E9. Label "A party is a legal entity such as a person, organization or household. Parties are related via the party relationship."
E10. BusinessObject "Victim"
E11. BusinessObject "Missing person"
E12. BusinessObject "Official Document"
E13. BusinessObject "Party"
E14. BusinessObject "Witness"
E15. BusinessObject "DocketEntry"
E16. BusinessObject "Evidence"
E17. BusinessObject "Missing Person Case"
E18. BusinessObject "Eyewitness"
E19. BusinessObject "Location"
E20. Container "Legend"
E21. BusinessObject "Person"
E22. BusinessObject "Organization"
E23. BusinessObject "Household"
E24. BusinessObject "Main Business concepts" (inside E20)
E25. Label "A location is a place on earth. In the example a town is within a region, within a country"
E26. Label "A sample Conceptual model describing missing persons. Party is an abstract concept describing any legal entity that plays a role in a Case and Events. A Case is be registered for 1 or more missing persons and it manages the location process via state changes. An event is something that happended at a point of time at a specific location and its evidence provides validity to the event."
E27. BusinessObject "Physical Location"
E28. BusinessObject "Address Location"
E29. BusinessObject "Business Object" (inside E20)
E30. BusinessObject "Business Object" (inside E20)

Relationships:
R1. Association from E13 to E6
R2. Association from E13 to E3
R3. Line from E13 to E9
R4. Specialization from E22 to E13
R5. Specialization from E23 to E13
R6. Specialization from E21 to E13
R7. Association from E4 to E19
R8. Association from E4 to E16
R9. Association from E3 to E4
R10. Association from E3 to E7
R11. Line from E3 to E1
R12. Line from E19 to E25
R13. Specialization from E5 to E4
R14. Specialization from E18 to E16
R15. Specialization from E12 to E16
R16. Specialization from E17 to E7
R17. Aggregation from E7 to E15
R18. Association from E7 to E4
R19. Specialization from E16 to E15
R20. Specialization from E11 to E3
R21. Association from E24 to E30 "related"
R22. Specialization from E29 to E24 "sub-type or specialization"
R23. Specialization from E14 to E3
R24. Specialization from E10 to E3
R25. Specialization from E28 to E19
R26. Specialization from E27 to E19
R27. Specialization from E8 to E4
R28. Line from E2 to E7
