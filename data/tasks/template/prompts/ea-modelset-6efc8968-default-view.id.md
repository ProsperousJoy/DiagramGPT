Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 38 elemen dan 43 hubungan.
Judul: Default View

Elemen:
E1. Grouping "Comportamento"
E2. Grouping "Estructura Activa"
E3. ApplicationService "Monitorização do uso da bica" (di dalam E1)
E4. ApplicationService "Contactar utilizador via email" (di dalam E1)
E5. ApplicationInterface "Contacto o utilizador"
E6. ApplicationService "Contactar utilizador via sms" (di dalam E1)
E7. ApplicationCollaboration "Execução de Segura de Pagamentos / Cobranças" (di dalam E2)
E8. ApplicationInterface "Dados da utilização da BICA" (di dalam E2)
E9. ApplicationService "Realizar Pagamentos/Devoluções" (di dalam E1)
E10. ApplicationComponent "BAIK-TAXAÇÃO" (di dalam E2)
E11. ApplicationComponent "BAIK-ERP"
E12. ApplicationComponent "BAIK-API"
E13. ApplicationService "GatewayBank"
E14. ApplicationInterface "BAIK-MEDIAÇÃO"
E15. ApplicationComponent "BAIK-BICA-APP" (di dalam E2)
E16. ApplicationService "Bloquear / Desbloquear a Bica"
E17. ApplicationInterface "Bloqueio / Desbloqueio da BICA" (di dalam E2)
E18. ApplicationComponent "BAIK-CRM" (di dalam E2)
E19. ApplicationService "Levantamento / Devolução da BICA"
E20. ApplicationInterface "Avaliação de Experiência" (di dalam E2)
E21. ApplicationService "Avaliar Experiência"
E22. ApplicationInterface "Gestão da conta do cliente" (di dalam E2)
E23. ApplicationService "Consultar dados do cliente" (di dalam E1)
E24. ApplicationService "Alteração de outras condições do serviço"
E25. ApplicationService "Alteração da Modalidade de Pagamento"
E26. ApplicationInterface "Registo" (di dalam E2)
E27. ApplicationComponent "BAIK-APP"
E28. ApplicationService "Desativação da conta do cliente" (di dalam E1)
E29. ApplicationService "Consultar Histórico" (di dalam E1)
E30. ApplicationService "Ativação da conta do cliente" (di dalam E1)
E31. ApplicationService "Registo do cliente" (di dalam E1)
E32. ApplicationService "Ativação da conta do cliente (copy)" (di dalam E2)
E33. ApplicationComponent "BAIK-APP-PRO"
E34. ApplicationInterface "UI" (di dalam E2)
E35. ApplicationService "Registo do Cliente"
E36. ApplicationService "Ativação da conta do cliente" (di dalam E1)
E37. ApplicationService "Verificação dos dados de resgisto" (di dalam E1)
E38. ApplicationService "Interação com utilizador" (di dalam E1)

Hubungan:
R1. Assignment dari E26 ke E35
R2. Assignment dari E26 ke E36
R3. Flow dari E26 ke E18
R4. Triggering dari E26 ke E37
R5. Assignment dari E34 ke E38
R6. Assignment dari E22 ke E28
R7. Assignment dari E22 ke E25
R8. Assignment dari E22 ke E24
R9. Assignment dari E22 ke E29
R10. Flow dari E22 ke E18
R11. Assignment dari E22 ke E23
R12. Assignment dari E20 ke E21
R13. Flow dari E20 ke E18
R14. Assignment dari E17 ke E16
R15. Assignment dari E17 ke E19
R16. Flow dari E17 ke E15
R17. Flow dari E17 ke E18
R18. Aggregation dari E7 ke E12
R19. Aggregation dari E7 ke E11
R20. Assignment dari E7 ke E9
R21. Flow dari E8 ke E18
R22. Assignment dari E8 ke E3
R23. Flow dari E10 ke E8
R24. Flow dari E18 ke E27
R25. Flow dari E18 ke E17
R26. Flow dari E18 ke E22
R27. Flow dari E18 ke E26
R28. Flow dari E18 ke E20
R29. Flow dari E18 ke E8
R30. Flow dari E15 ke E14
R31. Composition dari E11 ke E8
R32. Composition dari E11 ke E17
R33. Composition dari E11 ke E5
R34. Composition dari E11 ke E20
R35. Composition dari E11 ke E22
R36. Composition dari E11 ke E26
R37. Flow dari E14 ke E10
R38. Composition dari E27 ke E34
R39. Flow dari E27 ke E18
R40. Specialization dari E33 ke E27
R41. Serving dari E13 ke E12
R42. Assignment dari E5 ke E4
R43. Assignment dari E5 ke E6
