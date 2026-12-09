Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 53 elements and 34 relationships.
Title: Default View

Elements:
E1. Grouping "Roles y actores"
E2. BusinessActor "Empleados" (inside E1)
E3. BusinessActor "Clientes" (inside E1)
E4. BusinessRole "Consulta Productos" (inside E1)
E5. BusinessRole "Administracion Productos" (inside E1)
E6. BusinessRole "Campañas" (inside E1)
E7. BusinessRole "Consulta Ordenes" (inside E1)
E8. BusinessRole "Administracion ordenes" (inside E1)
E9. BusinessRole "Consulta Clientes" (inside E1)
E10. BusinessRole "Administracion Clientes" (inside E1)
E11. Grouping "Servicios externos"
E12. BusinessService "Consultar productos" (inside E11)
E13. BusinessService "Cancelar ordenes" (inside E11)
E14. BusinessService "Consultar ordenes" (inside E11)
E15. BusinessService "Administrar clientes" (inside E11)
E16. BusinessService "Consultar clientes" (inside E11)
E17. BusinessService "Consultar campañas" (inside E11)
E18. BusinessService "Administrar campañas" (inside E11)
E19. BusinessService "Administrar ordenes" (inside E11)
E20. BusinessService "Administrar productos" (inside E11)
E21. Grouping "Proceso de negocio"
E22. BusinessProcess "Macro proceso de pagos" (inside E21)
E23. BusinessProcess "Administrar conceptos de pago" (inside E22)
E24. BusinessProcess "´Pagar" (inside E22)
E25. BusinessProcess "Conciliar pagos" (inside E22)
E26. Grouping "Servicios externos de aplicación"
E27. ApplicationService "Servicio AdminsitrarConceptos" (inside E26)
E28. ApplicationService "GenerarPago" (inside E26)
E29. ApplicationService "GenerarConcliacionPago" (inside E26)
E30. ApplicationService "EliminarConceptoPago" (inside E27)
E31. ApplicationService "ModificarConceptoPago" (inside E27)
E32. ApplicationService "ConsultarConceptoPago" (inside E27)
E33. ApplicationService "IngresarConceptoPago" (inside E27)
E34. Grouping "Componentes de aplicacion"
E35. Grouping "Componentes externos aplicacion"
E36. ApplicationComponent "AdministrarConceptos" (inside E34)
E37. ApplicationComponent "Componente Financiero para GestionPagos" (inside E34)
E38. ApplicationInterface "cargar información transacciones" (inside E35)
E39. ApplicationComponent "ERP SAP" (inside E35)
E40. ApplicationComponent "GestionConciliaciones" (inside E34)
E41. ApplicationInterface "Web service interface" (inside E35)
E42. ApplicationComponent "Proveedor externo pagos en línea" (inside E35)
E43. Grouping "Servicios externos de infraestructura"
E44. TechnologyService "Servicio de archivos de conceptos de pagos" (inside E43)
E45. TechnologyService "Servicio de procesamiento de pagos" (inside E43)
E46. SystemSoftware "Conector" (inside E43)
E47. Grouping "Infraestructura"
E48. Node "AWS cloud" (inside E47)
E49. Node "AWS EC2" (inside E48)
E50. Node "Amazon RDS" (inside E48)
E51. SystemSoftware "ActiveDirectory" (inside E48)
E52. SystemSoftware "JBoss AS 7.1.0" (inside E49)
E53. SystemSoftware "Oracle 12g" (inside E50)

Relationships:
R1. Assignment from E2 to E4
R2. Triggering from E2 to E5
R3. Triggering from E2 to E6
R4. Triggering from E2 to E7
R5. Triggering from E2 to E8
R6. Triggering from E2 to E9
R7. Triggering from E2 to E10
R8. Serving from E18 to E6
R9. Serving from E15 to E3
R10. Serving from E12 to E3
R11. Serving from E13 to E3
R12. Serving from E14 to E3
R13. Serving from E17 to E3
R14. Serving from E16 to E3
R15. Triggering from E24 to E25
R16. Realization from E24 to E18
R17. Realization from E25 to E19
R18. Realization from E23 to E20
R19. Triggering from E23 to E24
R20. Serving from E28 to E24
R21. Serving from E29 to E25
R22. Serving from E27 to E23
R23. Realization from E36 to E27
R24. Realization from E37 to E28
R25. Realization from E40 to E29
R26. Serving from E40 to E41
R27. Serving from E40 to E38
R28. Serving from E38 to E39
R29. Serving from E41 to E42
R30. Serving from E49 to E50
R31. Realization from E49 to E45
R32. Realization from E49 to E44
R33. Serving from E44 to E36
R34. Serving from E45 to E37
