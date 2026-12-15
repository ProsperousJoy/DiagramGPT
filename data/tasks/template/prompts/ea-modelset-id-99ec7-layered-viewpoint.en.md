Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 42 elements and 39 relationships.
Title: Layered Viewpoint

Elements:
E1. Grouping "External Roles and Actors"
E2. BusinessRole "Cliente" (inside E1)
E3. Grouping "External Business Services"
E4. Product "PICKTRU" (inside E3)
E5. BusinessService "Serviço de Notificação" (inside E4)
E6. BusinessService "Serviço de Registo" (inside E4)
E7. BusinessService "Serviço de Instalação" (inside E4)
E8. BusinessService "Serviço de Alteração" (inside E4)
E9. Contract "Celebração de Contrato" (inside E4)
E10. Grouping "Business Processes and Internal Actors/Roles"
E11. BusinessProcess "P-ON" (inside E10)
E12. BusinessProcess "P-SET"
E13. BusinessProcess "P-SIGN" (inside E10)
E14. BusinessProcess "P-GO" (inside E10)
E15. BusinessCollaboration "Equipa de Instalação" (inside E10)
E16. BusinessCollaboration "Equipa de Hardware e Software" (inside E10)
E17. BusinessRole "Negociante" (inside E10)
E18. BusinessActor "Departamento de Vendas" (inside E10)
E19. BusinessRole "Chefe de Equipa" (inside E10)
E20. BusinessRole "Funcionário" (inside E10)
E21. BusinessActor "Unidade de Hardware" (inside E10)
E22. BusinessActor "Unidade de Software" (inside E10)
E23. BusinessActor "Departamento de Projetos" (inside E10)
E24. BusinessActor "Departamento de Operações" (inside E10)
E25. BusinessActor "PICK" (inside E10)
E26. Grouping "External Application Services"
E27. ApplicationService "Serviço de Notificação de Eventos" (inside E26)
E28. ApplicationService "Serviço de Teste" (inside E26)
E29. ApplicationService "Serviço de Armazenamento" (inside E26)
E30. Grouping "Application Components and Services"
E31. ApplicationCollaboration "Sistema STORE/RUN" (inside E30)
E32. ApplicationInterface "Sistema STORE" (inside E30)
E33. ApplicationService "Identificação de Visitantes" (inside E30)
E34. ApplicationComponent "RUN" (inside E30)
E35. ApplicationInterface "Interface TEST" (inside E30)
E36. ApplicationComponent "TEST" (inside E30)
E37. ApplicationComponent "Aplicação BOSS" (inside E30)
E38. ApplicationComponent "SMART" (inside E30)
E39. ApplicationService "Gestão Geral" (inside E30)
E40. ApplicationService "Gestão de Saídas" (inside E30)
E41. ApplicationService "Gestão de Identidades" (inside E30)
E42. ApplicationInterface "Sistemas do Cliente" (inside E30)

Relationships:
R1. Assignment from E38 to E33
R2. Aggregation from E38 to E32
R3. Serving from E33 to E34
R4. Realization from E31 to E27
R5. Aggregation from E31 to E32
R6. Aggregation from E31 to E34
R7. Assignment from E42 to E41
R8. Assignment from E42 to E40
R9. Assignment from E42 to E39
R10. Serving from E41 to E34
R11. Serving from E40 to E34
R12. Serving from E39 to E34
R13. Aggregation from E36 to E35
R14. Realization from E36 to E28
R15. Realization from E37 to E29
R16. Serving from E35 to E34
R17. Serving from E27 to E14
R18. Serving from E29 to E12
R19. Serving from E28 to E11
R20. Realization from E14 to E5
R21. Aggregation from E25 to E18
R22. Aggregation from E25 to E23
R23. Aggregation from E25 to E24
R24. Aggregation from E24 to E22
R25. Aggregation from E24 to E21
R26. Association from E23 to E15
R27. Assignment from E18 to E13
R28. Assignment from E17 to E13
R29. Association from E17 to E18
R30. Realization from E13 to E6
R31. Assignment from E15 to E12
R32. Aggregation from E15 to E19
R33. Aggregation from E15 to E20
R34. Assignment from E16 to E11
R35. Aggregation from E16 to E21
R36. Aggregation from E16 to E22
R37. Realization from E11 to E8
R38. Serving from E4 to E2
R39. Realization from E12 to E7
