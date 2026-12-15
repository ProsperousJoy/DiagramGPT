Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 42 elements and 35 relationships.
Title: Default View

Elements:
E1. Grouping "Estructura Activa"
E2. Grouping "Estructura Passiva"
E3. Grouping "Comportamento"
E4. BusinessService "Aquisição/Alteração das condições de serviço" (inside E3)
E5. BusinessRole "Usufruir do produto" (inside E1)
E6. BusinessActor "Cliente" (inside E1)
E7. BusinessProcess "Processo de utilização da app" (inside E3)
E8. BusinessService "Informações"
E9. BusinessService "Reclamação"
E10. Product "Aluguer Particular de Bicicletas"
E11. BusinessProcess "Processo de desactivação de conta" (inside E3)
E12. BusinessService "Desativação" (inside E3)
E13. BusinessProcess "Processo de alteração de condições de serviço" (inside E3)
E14. BusinessService "Levantamento, Utilização e Devolução"
E15. BusinessService "Registo de Clientes"
E16. BusinessProcess "Levantamento, Utilização e Devolução da bibicleta" (inside E3)
E17. BusinessProcess "Registo de cliente particular" (inside E3)
E18. BusinessProcess "Preenchimento formulario" (inside E17)
E19. BusinessProcess "Verificação dos dados" (inside E17)
E20. BusinessProcess "Envio do Token" (inside E17)
E21. BusinessProcess "Activação da conta" (inside E17)
E22. BusinessProcess "Verificação do registo" (inside E16)
E23. BusinessProcess "Levantamento de BICA" (inside E16)
E24. BusinessProcess "Utilização de BICA" (inside E16)
E25. BusinessProcess "Devolução de BICA" (inside E16)
E26. BusinessProcess "Pagamento/Devolução" (inside E16)
E27. ApplicationService "Contactar utilizador via email" (inside E3)
E28. ApplicationService "Monitorização do uso da bica" (inside E3)
E29. ApplicationService "Consultar dados do cliente" (inside E3)
E30. ApplicationService "Desbloqueio da BICA" (inside E3)
E31. ApplicationService "Bloqueio da BICA" (inside E3)
E32. ApplicationService "Ativação da conta do cliente" (inside E3)
E33. ApplicationService "Interação com utilizador (copy)" (inside E3)
E34. ApplicationService "Contactar utilizador via sms (copy)" (inside E3)
E35. ApplicationService "Realizar Pagamentos/Devoluções" (inside E3)
E36. ApplicationService "Interação com utilizador" (inside E3)
E37. ApplicationService "Alteração de outras condições do serviço" (inside E3)
E38. ApplicationService "Contactar utilizador via email" (inside E3)
E39. ApplicationService "Contactar utilizador via sms" (inside E3)
E40. ApplicationService "Registo do Cliente" (inside E3)
E41. ApplicationService "Registo do cliente" (inside E3)
E42. ApplicationService "Desativação da conta do cliente" (inside E3)

Relationships:
R1. Assignment from E5 to E7
R2. Assignment from E6 to E5
R3. Serving from E30 to E23
R4. Serving from E31 to E25
R5. Serving from E41 to E17
R6. Serving from E32 to E21
R7. Serving from E36 to E7
R8. Realization from E16 to E14
R9. Triggering from E23 to E24
R10. Triggering from E24 to E25
R11. Triggering from E25 to E26
R12. Triggering from E22 to E23
R13. Realization from E17 to E15
R14. Triggering from E18 to E19
R15. Triggering from E19 to E20
R16. Triggering from E20 to E21
R17. Serving from E37 to E13
R18. Serving from E33 to E18
R19. Realization from E11 to E12
R20. Serving from E42 to E11
R21. Serving from E40 to E19
R22. Serving from E39 to E20
R23. Serving from E38 to E21
R24. Serving from E29 to E22
R25. Serving from E28 to E24
R26. Serving from E35 to E26
R27. Serving from E27 to E26
R28. Realization from E13 to E4
R29. Serving from E34 to E26
R30. Composition from E10 to E8
R31. Composition from E10 to E12
R32. Composition from E10 to E9
R33. Composition from E10 to E15
R34. Composition from E10 to E14
R35. Composition from E10 to E4
