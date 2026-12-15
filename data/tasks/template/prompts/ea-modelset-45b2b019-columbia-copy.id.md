Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 30 elemen dan 28 hubungan.
Judul: Columbia (copy)

Elemen:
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
E24. BusinessObject "Main Business concepts" (di dalam E20)
E25. Label "A location is a place on earth. In the example a town is within a region, within a country"
E26. Label "A sample Conceptual model describing missing persons. Party is an abstract concept describing any legal entity that plays a role in a Case and Events. A Case is be registered for 1 or more missing persons and it manages the location process via state changes. An event is something that happended at a point of time at a specific location and its evidence provides validity to the event."
E27. BusinessObject "Physical Location"
E28. BusinessObject "Address Location"
E29. BusinessObject "Business Object" (di dalam E20)
E30. BusinessObject "Business Object" (di dalam E20)

Hubungan:
R1. Association dari E13 ke E6
R2. Association dari E13 ke E3
R3. Line dari E13 ke E9
R4. Specialization dari E22 ke E13
R5. Specialization dari E23 ke E13
R6. Specialization dari E21 ke E13
R7. Association dari E4 ke E19
R8. Association dari E4 ke E16
R9. Association dari E3 ke E4
R10. Association dari E3 ke E7
R11. Line dari E3 ke E1
R12. Line dari E19 ke E25
R13. Specialization dari E5 ke E4
R14. Specialization dari E18 ke E16
R15. Specialization dari E12 ke E16
R16. Specialization dari E17 ke E7
R17. Aggregation dari E7 ke E15
R18. Association dari E7 ke E4
R19. Specialization dari E16 ke E15
R20. Specialization dari E11 ke E3
R21. Association dari E24 ke E30 "related"
R22. Specialization dari E29 ke E24 "sub-type or specialization"
R23. Specialization dari E14 ke E3
R24. Specialization dari E10 ke E3
R25. Specialization dari E28 ke E19
R26. Specialization dari E27 ke E19
R27. Specialization dari E8 ke E4
R28. Line dari E2 ke E7
