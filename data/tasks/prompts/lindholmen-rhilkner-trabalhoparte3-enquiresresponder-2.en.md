Draw the following UML diagram in UML XMI. It has 29 elements and 6 relationships.
Title: EnquiresResponder

Elements:
E1. Class "EnquirerGeneric"
E2. Operation "connect" (inside E1)
E3. Operation "discover" (inside E1)
E4. Class "EnquirerAnimals"
E5. Class "IResponder"
E6. Class "ResponderGeneric"
E7. Class "EnquirerLCC"
E8. Operation "Perguntas" (inside E7)
E9. Class "EnquirerMaze"
E10. Operation "Passou" (inside E9)
E11. Operation "Volta" (inside E9)
E12. Class "ResponderAnimals"
E13. Operation "ResponderAnimals" (inside E12)
E14. Class "ResponderMaze"
E15. Operation "ResponderMaze" (inside E14)
E16. Operation "scenario" (inside E14)
E17. Operation "move" (inside E14)
E18. Operation "finalAnswer" (inside E14)
E19. Operation "ask" (inside E14)
E20. Class "ResponderLCC"
E21. Operation "scenario" (inside E20)
E22. Operation "move" (inside E20)
E23. Operation "ask" (inside E20)
E24. Operation "ResponderMaze" (inside E20)
E25. Operation "finalAnswer" (inside E20)
E26. Class "IDeclaracao"
E27. Class "Posicao"
E28. Class "IObjetoConhecimento"
E29. Class "IStatistics"

Relationships:
R1. Generalization from E14 to E6
R2. Generalization from E12 to E6
R3. Generalization from E20 to E6
R4. Generalization from E4 to E1
R5. Generalization from E9 to E1
R6. Generalization from E7 to E1
