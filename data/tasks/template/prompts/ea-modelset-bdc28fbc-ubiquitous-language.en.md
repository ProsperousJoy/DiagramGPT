Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 10 relationships.
Title: ubiquitous language

Elements:
E1. BusinessObject "domain models"
E2. Grouping "Language of specialists in the subject area"
E3. Grouping "Language of technical specialists"
E4. Grouping "ubiquitous language"
E5. Outcome "A shared language removes the need to translate from business speak into technical language and vice versa. Without a shared language, you cannot create a shared model."
E6. Requirement "Unambiguous interpretation of concepts and terms"
E7. Representation "diagram" (inside E4)
E8. Representation "Dictionary" (inside E4)
E9. BusinessObject "entities names" (inside E8)
E10. BusinessObject "operations names" (inside E8)
E11. Requirement "The concepts should not contradict each other"
E12. Label "In conversation, documents, code, everyone should use a single terminology of the ubiquitous language" (inside E4)
E13. BusinessCollaboration "Business Collaboration"
E14. BusinessInteraction "To create a common language for interaction between programmers and specialists in the subject area"
E15. BusinessObject "rules" (inside E8)
E16. BusinessActor "Domain specialist" (inside E13)
E17. Requirement "Terms cover all the phenomena of the domain associated with the program being implemented"
E18. BusinessObject "DDD terms" (inside E8)
E19. BusinessActor "Program developer" (inside E13)
E20. BusinessObject "business patterns names" (inside E8)
E21. BusinessObject "names of bounded contexts" (inside E8)

Relationships:
R1. Assignment from E14 to E4
R2. Realization from E14 to E5
R3. Assignment from E13 to E14
R4. Association from E4 to E6
R5. Association from E4 to E17
R6. Specialization from E4 to E3
R7. Specialization from E4 to E2
R8. Realization from E7 to E1
R9. Realization from E8 to E1 "The model should be the basis for the language"
R10. Association from E11 to E4
