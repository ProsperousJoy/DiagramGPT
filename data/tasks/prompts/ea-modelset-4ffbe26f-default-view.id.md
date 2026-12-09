Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 53 elemen dan 34 hubungan.
Judul: Default View

Elemen:
E1. Grouping "Roles y actores"
E2. BusinessActor "Empleados" (di dalam E1)
E3. BusinessActor "Clientes" (di dalam E1)
E4. BusinessRole "Consulta Productos" (di dalam E1)
E5. BusinessRole "Administracion Productos" (di dalam E1)
E6. BusinessRole "Campañas" (di dalam E1)
E7. BusinessRole "Consulta Ordenes" (di dalam E1)
E8. BusinessRole "Administracion ordenes" (di dalam E1)
E9. BusinessRole "Consulta Clientes" (di dalam E1)
E10. BusinessRole "Administracion Clientes" (di dalam E1)
E11. Grouping "Servicios externos"
E12. BusinessService "Consultar productos" (di dalam E11)
E13. BusinessService "Cancelar ordenes" (di dalam E11)
E14. BusinessService "Consultar ordenes" (di dalam E11)
E15. BusinessService "Administrar clientes" (di dalam E11)
E16. BusinessService "Consultar clientes" (di dalam E11)
E17. BusinessService "Consultar campañas" (di dalam E11)
E18. BusinessService "Administrar campañas" (di dalam E11)
E19. BusinessService "Administrar ordenes" (di dalam E11)
E20. BusinessService "Administrar productos" (di dalam E11)
E21. Grouping "Proceso de negocio"
E22. BusinessProcess "Macro proceso de pagos" (di dalam E21)
E23. BusinessProcess "Administrar conceptos de pago" (di dalam E22)
E24. BusinessProcess "´Pagar" (di dalam E22)
E25. BusinessProcess "Conciliar pagos" (di dalam E22)
E26. Grouping "Servicios externos de aplicación"
E27. ApplicationService "Servicio AdminsitrarConceptos" (di dalam E26)
E28. ApplicationService "GenerarPago" (di dalam E26)
E29. ApplicationService "GenerarConcliacionPago" (di dalam E26)
E30. ApplicationService "EliminarConceptoPago" (di dalam E27)
E31. ApplicationService "ModificarConceptoPago" (di dalam E27)
E32. ApplicationService "ConsultarConceptoPago" (di dalam E27)
E33. ApplicationService "IngresarConceptoPago" (di dalam E27)
E34. Grouping "Componentes de aplicacion"
E35. Grouping "Componentes externos aplicacion"
E36. ApplicationComponent "AdministrarConceptos" (di dalam E34)
E37. ApplicationComponent "Componente Financiero para GestionPagos" (di dalam E34)
E38. ApplicationInterface "cargar información transacciones" (di dalam E35)
E39. ApplicationComponent "ERP SAP" (di dalam E35)
E40. ApplicationComponent "GestionConciliaciones" (di dalam E34)
E41. ApplicationInterface "Web service interface" (di dalam E35)
E42. ApplicationComponent "Proveedor externo pagos en línea" (di dalam E35)
E43. Grouping "Servicios externos de infraestructura"
E44. TechnologyService "Servicio de archivos de conceptos de pagos" (di dalam E43)
E45. TechnologyService "Servicio de procesamiento de pagos" (di dalam E43)
E46. SystemSoftware "Conector" (di dalam E43)
E47. Grouping "Infraestructura"
E48. Node "AWS cloud" (di dalam E47)
E49. Node "AWS EC2" (di dalam E48)
E50. Node "Amazon RDS" (di dalam E48)
E51. SystemSoftware "ActiveDirectory" (di dalam E48)
E52. SystemSoftware "JBoss AS 7.1.0" (di dalam E49)
E53. SystemSoftware "Oracle 12g" (di dalam E50)

Hubungan:
R1. Assignment dari E2 ke E4
R2. Triggering dari E2 ke E5
R3. Triggering dari E2 ke E6
R4. Triggering dari E2 ke E7
R5. Triggering dari E2 ke E8
R6. Triggering dari E2 ke E9
R7. Triggering dari E2 ke E10
R8. Serving dari E18 ke E6
R9. Serving dari E15 ke E3
R10. Serving dari E12 ke E3
R11. Serving dari E13 ke E3
R12. Serving dari E14 ke E3
R13. Serving dari E17 ke E3
R14. Serving dari E16 ke E3
R15. Triggering dari E24 ke E25
R16. Realization dari E24 ke E18
R17. Realization dari E25 ke E19
R18. Realization dari E23 ke E20
R19. Triggering dari E23 ke E24
R20. Serving dari E28 ke E24
R21. Serving dari E29 ke E25
R22. Serving dari E27 ke E23
R23. Realization dari E36 ke E27
R24. Realization dari E37 ke E28
R25. Realization dari E40 ke E29
R26. Serving dari E40 ke E41
R27. Serving dari E40 ke E38
R28. Serving dari E38 ke E39
R29. Serving dari E41 ke E42
R30. Serving dari E49 ke E50
R31. Realization dari E49 ke E45
R32. Realization dari E49 ke E44
R33. Serving dari E44 ke E36
R34. Serving dari E45 ke E37
