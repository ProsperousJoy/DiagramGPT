Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 10 hubungan.
Judul: ubiquitous language

Elemen:
E1. BusinessObject "domain models"
E2. Grouping "Language of specialists in the subject area"
E3. Grouping "Language of technical specialists"
E4. Grouping "ubiquitous language"
E5. Outcome "A shared language removes the need to translate from business speak into technical language and vice versa. Without a shared language, you cannot create a shared model."
E6. Requirement "Unambiguous interpretation of concepts and terms"
E7. Representation "diagram" (di dalam E4)
E8. Representation "Dictionary" (di dalam E4)
E9. BusinessObject "entities names" (di dalam E8)
E10. BusinessObject "operations names" (di dalam E8)
E11. Requirement "The concepts should not contradict each other"
E12. Label "In conversation, documents, code, everyone should use a single terminology of the ubiquitous language" (di dalam E4)
E13. BusinessCollaboration "Business Collaboration"
E14. BusinessInteraction "To create a common language for interaction between programmers and specialists in the subject area"
E15. BusinessObject "rules" (di dalam E8)
E16. BusinessActor "Domain specialist" (di dalam E13)
E17. Requirement "Terms cover all the phenomena of the domain associated with the program being implemented"
E18. BusinessObject "DDD terms" (di dalam E8)
E19. BusinessActor "Program developer" (di dalam E13)
E20. BusinessObject "business patterns names" (di dalam E8)
E21. BusinessObject "names of bounded contexts" (di dalam E8)

Hubungan:
R1. Assignment dari E14 ke E4
R2. Realization dari E14 ke E5
R3. Assignment dari E13 ke E14
R4. Association dari E4 ke E6
R5. Association dari E4 ke E17
R6. Specialization dari E4 ke E3
R7. Specialization dari E4 ke E2
R8. Realization dari E7 ke E1
R9. Realization dari E8 ke E1 "The model should be the basis for the language"
R10. Association dari E11 ke E4
