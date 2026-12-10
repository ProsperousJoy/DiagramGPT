Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 52 elemen dan 60 hubungan.
Judul: Default View

Elemen:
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
E34. ApplicationComponent "BAIK-TAXAÇÃO" (di dalam E3)
E35. ApplicationInterface "BAIK-MEDIAÇÃO"
E36. ApplicationComponent "BAIK-API" (di dalam E3)
E37. ApplicationComponent "BICA-APP" (di dalam E3)
E38. SystemSoftware "VM1" (di dalam E2)
E39. SystemSoftware "VM 2" (di dalam E2)
E40. SystemSoftware "VM 4" (di dalam E2)
E41. SystemSoftware "VM 3" (di dalam E2)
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

Hubungan:
R1. Serving dari E40 ke E36
R2. Serving dari E39 ke E31
R3. Serving dari E38 ke E34
R4. Serving dari E38 ke E33
R5. Serving dari E41 ke E35
R6. Assignment dari E42 ke E39
R7. Assignment dari E42 ke E41
R8. Assignment dari E42 ke E40
R9. Assignment dari E42 ke E38
R10. Serving dari E45 ke E18
R11. Composition dari E49 ke E52
R12. Realization dari E49 ke E48
R13. Realization dari E49 ke E51
R14. Realization dari E43 ke E45
R15. Serving dari E48 ke E37
R16. Serving dari E51 ke E37
R17. Specialization dari E19 ke E18
R18. Composition dari E46 ke E47
R19. Specialization dari E46 ke E43
R20. Specialization dari E44 ke E43
R21. Composition dari E44 ke E50
R22. Serving dari E28 ke E14
R23. Serving dari E26 ke E14
R24. Serving dari E32 ke E8
R25. Aggregation dari E27 ke E18
R26. Aggregation dari E27 ke E31
R27. Aggregation dari E27 ke E33
R28. Serving dari E27 ke E28
R29. Serving dari E27 ke E26
R30. Serving dari E27 ke E32
R31. Serving dari E27 ke E25
R32. Serving dari E25 ke E16
R33. Aggregation dari E23 ke E37
R34. Aggregation dari E23 ke E33
R35. Aggregation dari E23 ke E31
R36. Aggregation dari E23 ke E18
R37. Serving dari E23 ke E30
R38. Serving dari E23 ke E29
R39. Serving dari E29 ke E12
R40. Aggregation dari E20 ke E35
R41. Aggregation dari E20 ke E33
R42. Aggregation dari E20 ke E34
R43. Aggregation dari E20 ke E36
R44. Aggregation dari E20 ke E37
R45. Serving dari E20 ke E22
R46. Serving dari E20 ke E24
R47. Realization dari E14 ke E13
R48. Realization dari E12 ke E9
R49. Realization dari E8 ke E7
R50. Realization dari E16 ke E17
R51. Composition dari E10 ke E9
R52. Composition dari E10 ke E7
R53. Composition dari E10 ke E17
R54. Composition dari E10 ke E15
R55. Composition dari E10 ke E6
R56. Composition dari E10 ke E13
R57. Serving dari E24 ke E12
R58. Assignment dari E5 ke E4
R59. Assignment dari E4 ke E11
R60. Serving dari E21 ke E11
