Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 52 elements and 60 relationships.
Title: Default View

Elements:
E1. Grouping "Estructura Passiva"
E2. Grouping "Comportamento"
E3. Grouping "Estructura Activa"
E4. BusinessRole "Usufruir do produto"
E5. BusinessActor "Cliente"
E6. BusinessService "Informações"
E7. BusinessService "Desativação"
E8. BusinessProcess "Processo de desactivação de conta"
E9. BusinessService "Levantamento, Utilização e Devolução"
E10. Product "Aluguer Particular de Bicicletas"
E11. BusinessProcess "Processo de utilização da app"
E12. BusinessProcess "Levantamento, Utilização e Devolução da bibicleta"
E13. BusinessService "Registo de Clientes"
E14. BusinessProcess "Registo de cliente"
E15. BusinessService "Reclamação"
E16. BusinessProcess "Processo de alteração de condições de serviço"
E17. BusinessService "Aquisição/Alteração das condições de serviço"
E18. ApplicationComponent "BAIK-APP"
E19. ApplicationComponent "BAIK-APP-PRO"
E20. ApplicationCollaboration "Calculo de taxação/monitorização da BICA e efectivação de pagamentos"
E21. ApplicationService "Interação com utilizador"
E22. ApplicationService "Realizar Pagamentos"
E23. ApplicationCollaboration "Levantamento e devolução da BICA"
E24. ApplicationService "Monitorização do uso da bica"
E25. ApplicationService "Alteração de outras condições do serviço"
E26. ApplicationService "Ativação da conta do cliente"
E27. ApplicationCollaboration "Realização do pedido do utlizador"
E28. ApplicationService "Registo do cliente"
E29. ApplicationService "Bloquear / Desbloquear a Bica"
E30. ApplicationService "Levantamento / Devolução da BICA"
E31. ApplicationComponent "BAIK-CRM"
E32. ApplicationService "Desativação da conta do cliente"
E33. ApplicationComponent "BAIK-ERP"
E34. ApplicationComponent "BAIK-TAXAÇÃO" (inside E3)
E35. ApplicationInterface "BAIK-MEDIAÇÃO"
E36. ApplicationComponent "BAIK-API" (inside E3)
E37. ApplicationComponent "BICA-APP" (inside E3)
E38. SystemSoftware "VM1" (inside E2)
E39. SystemSoftware "VM 2" (inside E2)
E40. SystemSoftware "VM 4" (inside E2)
E41. SystemSoftware "VM 3" (inside E2)
E42. Node "Cluster"
E43. Node "Mobile"
E44. Device "Android Mobile"
E45. TechnologyService "Comunicação"
E46. Device "iOS Mobile"
E47. SystemSoftware "iOS 10+"
E48. TechnologyService "GPS"
E49. Device "Raspberry Pi 3B"
E50. SystemSoftware "Android 6+"
E51. TechnologyService "Bloqueio / Desbloqueio"
E52. SystemSoftware "Raspian OS"

Relationships:
R1. Serving from E40 to E36
R2. Serving from E39 to E31
R3. Serving from E38 to E34
R4. Serving from E38 to E33
R5. Serving from E41 to E35
R6. Assignment from E42 to E39
R7. Assignment from E42 to E41
R8. Assignment from E42 to E40
R9. Assignment from E42 to E38
R10. Serving from E45 to E18
R11. Composition from E49 to E52
R12. Realization from E49 to E48
R13. Realization from E49 to E51
R14. Realization from E43 to E45
R15. Serving from E48 to E37
R16. Serving from E51 to E37
R17. Specialization from E19 to E18
R18. Composition from E46 to E47
R19. Specialization from E46 to E43
R20. Specialization from E44 to E43
R21. Composition from E44 to E50
R22. Serving from E28 to E14
R23. Serving from E26 to E14
R24. Serving from E32 to E8
R25. Aggregation from E27 to E18
R26. Aggregation from E27 to E31
R27. Aggregation from E27 to E33
R28. Serving from E27 to E28
R29. Serving from E27 to E26
R30. Serving from E27 to E32
R31. Serving from E27 to E25
R32. Serving from E25 to E16
R33. Aggregation from E23 to E37
R34. Aggregation from E23 to E33
R35. Aggregation from E23 to E31
R36. Aggregation from E23 to E18
R37. Serving from E23 to E30
R38. Serving from E23 to E29
R39. Serving from E29 to E12
R40. Aggregation from E20 to E35
R41. Aggregation from E20 to E33
R42. Aggregation from E20 to E34
R43. Aggregation from E20 to E36
R44. Aggregation from E20 to E37
R45. Serving from E20 to E22
R46. Serving from E20 to E24
R47. Realization from E14 to E13
R48. Realization from E12 to E9
R49. Realization from E8 to E7
R50. Realization from E16 to E17
R51. Composition from E10 to E9
R52. Composition from E10 to E7
R53. Composition from E10 to E17
R54. Composition from E10 to E15
R55. Composition from E10 to E6
R56. Composition from E10 to E13
R57. Serving from E24 to E12
R58. Assignment from E5 to E4
R59. Assignment from E4 to E11
R60. Serving from E21 to E11
