Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 38 elements and 43 relationships.
Title: Default View

Elements:
E1. Grouping "Comportamento"
E2. Grouping "Estructura Activa"
E3. ApplicationService "Monitorização do uso da bica" (inside E1)
E4. ApplicationService "Contactar utilizador via email" (inside E1)
E5. ApplicationInterface "Contacto o utilizador"
E6. ApplicationService "Contactar utilizador via sms" (inside E1)
E7. ApplicationCollaboration "Execução de Segura de Pagamentos / Cobranças" (inside E2)
E8. ApplicationInterface "Dados da utilização da BICA" (inside E2)
E9. ApplicationService "Realizar Pagamentos/Devoluções" (inside E1)
E10. ApplicationComponent "BAIK-TAXAÇÃO" (inside E2)
E11. ApplicationComponent "BAIK-ERP"
E12. ApplicationComponent "BAIK-API"
E13. ApplicationService "GatewayBank"
E14. ApplicationInterface "BAIK-MEDIAÇÃO"
E15. ApplicationComponent "BAIK-BICA-APP" (inside E2)
E16. ApplicationService "Bloquear / Desbloquear a Bica"
E17. ApplicationInterface "Bloqueio / Desbloqueio da BICA" (inside E2)
E18. ApplicationComponent "BAIK-CRM" (inside E2)
E19. ApplicationService "Levantamento / Devolução da BICA"
E20. ApplicationInterface "Avaliação de Experiência" (inside E2)
E21. ApplicationService "Avaliar Experiência"
E22. ApplicationInterface "Gestão da conta do cliente" (inside E2)
E23. ApplicationService "Consultar dados do cliente" (inside E1)
E24. ApplicationService "Alteração de outras condições do serviço"
E25. ApplicationService "Alteração da Modalidade de Pagamento"
E26. ApplicationInterface "Registo" (inside E2)
E27. ApplicationComponent "BAIK-APP"
E28. ApplicationService "Desativação da conta do cliente" (inside E1)
E29. ApplicationService "Consultar Histórico" (inside E1)
E30. ApplicationService "Ativação da conta do cliente" (inside E1)
E31. ApplicationService "Registo do cliente" (inside E1)
E32. ApplicationService "Ativação da conta do cliente (copy)" (inside E2)
E33. ApplicationComponent "BAIK-APP-PRO"
E34. ApplicationInterface "UI" (inside E2)
E35. ApplicationService "Registo do Cliente"
E36. ApplicationService "Ativação da conta do cliente" (inside E1)
E37. ApplicationService "Verificação dos dados de resgisto" (inside E1)
E38. ApplicationService "Interação com utilizador" (inside E1)

Relationships:
R1. Assignment from E26 to E35
R2. Assignment from E26 to E36
R3. Flow from E26 to E18
R4. Triggering from E26 to E37
R5. Assignment from E34 to E38
R6. Assignment from E22 to E28
R7. Assignment from E22 to E25
R8. Assignment from E22 to E24
R9. Assignment from E22 to E29
R10. Flow from E22 to E18
R11. Assignment from E22 to E23
R12. Assignment from E20 to E21
R13. Flow from E20 to E18
R14. Assignment from E17 to E16
R15. Assignment from E17 to E19
R16. Flow from E17 to E15
R17. Flow from E17 to E18
R18. Aggregation from E7 to E12
R19. Aggregation from E7 to E11
R20. Assignment from E7 to E9
R21. Flow from E8 to E18
R22. Assignment from E8 to E3
R23. Flow from E10 to E8
R24. Flow from E18 to E27
R25. Flow from E18 to E17
R26. Flow from E18 to E22
R27. Flow from E18 to E26
R28. Flow from E18 to E20
R29. Flow from E18 to E8
R30. Flow from E15 to E14
R31. Composition from E11 to E8
R32. Composition from E11 to E17
R33. Composition from E11 to E5
R34. Composition from E11 to E20
R35. Composition from E11 to E22
R36. Composition from E11 to E26
R37. Flow from E14 to E10
R38. Composition from E27 to E34
R39. Flow from E27 to E18
R40. Specialization from E33 to E27
R41. Serving from E13 to E12
R42. Assignment from E5 to E4
R43. Assignment from E5 to E6
