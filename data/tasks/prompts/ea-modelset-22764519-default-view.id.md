Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 42 elemen dan 35 hubungan.
Judul: Default View

Elemen:
E1. Grouping "Estructura Activa"
E2. Grouping "Estructura Passiva"
E3. Grouping "Comportamento"
E4. BusinessService "Aquisição/Alteração das condições de serviço" (di dalam E3)
E5. BusinessRole "Usufruir do produto" (di dalam E1)
E6. BusinessActor "Cliente" (di dalam E1)
E7. BusinessProcess "Processo de utilização da app" (di dalam E3)
E8. BusinessService "Informações"
E9. BusinessService "Reclamação"
E10. Product "Aluguer Particular de Bicicletas"
E11. BusinessProcess "Processo de desactivação de conta" (di dalam E3)
E12. BusinessService "Desativação" (di dalam E3)
E13. BusinessProcess "Processo de alteração de condições de serviço" (di dalam E3)
E14. BusinessService "Levantamento, Utilização e Devolução"
E15. BusinessService "Registo de Clientes"
E16. BusinessProcess "Levantamento, Utilização e Devolução da bibicleta" (di dalam E3)
E17. BusinessProcess "Registo de cliente particular" (di dalam E3)
E18. BusinessProcess "Preenchimento formulario" (di dalam E17)
E19. BusinessProcess "Verificação dos dados" (di dalam E17)
E20. BusinessProcess "Envio do Token" (di dalam E17)
E21. BusinessProcess "Activação da conta" (di dalam E17)
E22. BusinessProcess "Verificação do registo" (di dalam E16)
E23. BusinessProcess "Levantamento de BICA" (di dalam E16)
E24. BusinessProcess "Utilização de BICA" (di dalam E16)
E25. BusinessProcess "Devolução de BICA" (di dalam E16)
E26. BusinessProcess "Pagamento/Devolução" (di dalam E16)
E27. ApplicationService "Contactar utilizador via email" (di dalam E3)
E28. ApplicationService "Monitorização do uso da bica" (di dalam E3)
E29. ApplicationService "Consultar dados do cliente" (di dalam E3)
E30. ApplicationService "Desbloqueio da BICA" (di dalam E3)
E31. ApplicationService "Bloqueio da BICA" (di dalam E3)
E32. ApplicationService "Ativação da conta do cliente" (di dalam E3)
E33. ApplicationService "Interação com utilizador (copy)" (di dalam E3)
E34. ApplicationService "Contactar utilizador via sms (copy)" (di dalam E3)
E35. ApplicationService "Realizar Pagamentos/Devoluções" (di dalam E3)
E36. ApplicationService "Interação com utilizador" (di dalam E3)
E37. ApplicationService "Alteração de outras condições do serviço" (di dalam E3)
E38. ApplicationService "Contactar utilizador via email" (di dalam E3)
E39. ApplicationService "Contactar utilizador via sms" (di dalam E3)
E40. ApplicationService "Registo do Cliente" (di dalam E3)
E41. ApplicationService "Registo do cliente" (di dalam E3)
E42. ApplicationService "Desativação da conta do cliente" (di dalam E3)

Hubungan:
R1. Assignment dari E5 ke E7
R2. Assignment dari E6 ke E5
R3. Serving dari E30 ke E23
R4. Serving dari E31 ke E25
R5. Serving dari E41 ke E17
R6. Serving dari E32 ke E21
R7. Serving dari E36 ke E7
R8. Realization dari E16 ke E14
R9. Triggering dari E23 ke E24
R10. Triggering dari E24 ke E25
R11. Triggering dari E25 ke E26
R12. Triggering dari E22 ke E23
R13. Realization dari E17 ke E15
R14. Triggering dari E18 ke E19
R15. Triggering dari E19 ke E20
R16. Triggering dari E20 ke E21
R17. Serving dari E37 ke E13
R18. Serving dari E33 ke E18
R19. Realization dari E11 ke E12
R20. Serving dari E42 ke E11
R21. Serving dari E40 ke E19
R22. Serving dari E39 ke E20
R23. Serving dari E38 ke E21
R24. Serving dari E29 ke E22
R25. Serving dari E28 ke E24
R26. Serving dari E35 ke E26
R27. Serving dari E27 ke E26
R28. Realization dari E13 ke E4
R29. Serving dari E34 ke E26
R30. Composition dari E10 ke E8
R31. Composition dari E10 ke E12
R32. Composition dari E10 ke E9
R33. Composition dari E10 ke E15
R34. Composition dari E10 ke E14
R35. Composition dari E10 ke E4
