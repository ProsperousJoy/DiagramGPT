Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 42 elemen dan 39 hubungan.
Judul: Layered Viewpoint

Elemen:
E1. Grouping "External Roles and Actors"
E2. BusinessRole "Cliente" (di dalam E1)
E3. Grouping "External Business Services"
E4. Product "PICKTRU" (di dalam E3)
E5. BusinessService "Serviço de Notificação" (di dalam E4)
E6. BusinessService "Serviço de Registo" (di dalam E4)
E7. BusinessService "Serviço de Instalação" (di dalam E4)
E8. BusinessService "Serviço de Alteração" (di dalam E4)
E9. Contract "Celebração de Contrato" (di dalam E4)
E10. Grouping "Business Processes and Internal Actors/Roles"
E11. BusinessProcess "P-ON" (di dalam E10)
E12. BusinessProcess "P-SET"
E13. BusinessProcess "P-SIGN" (di dalam E10)
E14. BusinessProcess "P-GO" (di dalam E10)
E15. BusinessCollaboration "Equipa de Instalação" (di dalam E10)
E16. BusinessCollaboration "Equipa de Hardware e Software" (di dalam E10)
E17. BusinessRole "Negociante" (di dalam E10)
E18. BusinessActor "Departamento de Vendas" (di dalam E10)
E19. BusinessRole "Chefe de Equipa" (di dalam E10)
E20. BusinessRole "Funcionário" (di dalam E10)
E21. BusinessActor "Unidade de Hardware" (di dalam E10)
E22. BusinessActor "Unidade de Software" (di dalam E10)
E23. BusinessActor "Departamento de Projetos" (di dalam E10)
E24. BusinessActor "Departamento de Operações" (di dalam E10)
E25. BusinessActor "PICK" (di dalam E10)
E26. Grouping "External Application Services"
E27. ApplicationService "Serviço de Notificação de Eventos" (di dalam E26)
E28. ApplicationService "Serviço de Teste" (di dalam E26)
E29. ApplicationService "Serviço de Armazenamento" (di dalam E26)
E30. Grouping "Application Components and Services"
E31. ApplicationCollaboration "Sistema STORE/RUN" (di dalam E30)
E32. ApplicationInterface "Sistema STORE" (di dalam E30)
E33. ApplicationService "Identificação de Visitantes" (di dalam E30)
E34. ApplicationComponent "RUN" (di dalam E30)
E35. ApplicationInterface "Interface TEST" (di dalam E30)
E36. ApplicationComponent "TEST" (di dalam E30)
E37. ApplicationComponent "Aplicação BOSS" (di dalam E30)
E38. ApplicationComponent "SMART" (di dalam E30)
E39. ApplicationService "Gestão Geral" (di dalam E30)
E40. ApplicationService "Gestão de Saídas" (di dalam E30)
E41. ApplicationService "Gestão de Identidades" (di dalam E30)
E42. ApplicationInterface "Sistemas do Cliente" (di dalam E30)

Hubungan:
R1. Assignment dari E38 ke E33
R2. Aggregation dari E38 ke E32
R3. Serving dari E33 ke E34
R4. Realization dari E31 ke E27
R5. Aggregation dari E31 ke E32
R6. Aggregation dari E31 ke E34
R7. Assignment dari E42 ke E41
R8. Assignment dari E42 ke E40
R9. Assignment dari E42 ke E39
R10. Serving dari E41 ke E34
R11. Serving dari E40 ke E34
R12. Serving dari E39 ke E34
R13. Aggregation dari E36 ke E35
R14. Realization dari E36 ke E28
R15. Realization dari E37 ke E29
R16. Serving dari E35 ke E34
R17. Serving dari E27 ke E14
R18. Serving dari E29 ke E12
R19. Serving dari E28 ke E11
R20. Realization dari E14 ke E5
R21. Aggregation dari E25 ke E18
R22. Aggregation dari E25 ke E23
R23. Aggregation dari E25 ke E24
R24. Aggregation dari E24 ke E22
R25. Aggregation dari E24 ke E21
R26. Association dari E23 ke E15
R27. Assignment dari E18 ke E13
R28. Assignment dari E17 ke E13
R29. Association dari E17 ke E18
R30. Realization dari E13 ke E6
R31. Assignment dari E15 ke E12
R32. Aggregation dari E15 ke E19
R33. Aggregation dari E15 ke E20
R34. Assignment dari E16 ke E11
R35. Aggregation dari E16 ke E21
R36. Aggregation dari E16 ke E22
R37. Realization dari E11 ke E8
R38. Serving dari E4 ke E2
R39. Realization dari E12 ke E7
