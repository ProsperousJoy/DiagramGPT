Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 36 elements and 19 relationships.
Title: Compra

Elements:
E1. Grouping "Roles y actores"
E2. BusinessActor "Analista de ventas" (inside E1)
E3. BusinessActor "Cliente" (inside E1)
E4. BusinessRole "Analista de ventas" (inside E1)
E5. BusinessRole "comprador" (inside E1)
E6. Grouping "Servicios de negocio"
E7. BusinessService "Comprar paquete" (inside E6)
E8. BusinessService "Comprar boletas evento" (inside E7)
E9. BusinessService "Comprar transporte" (inside E7)
E10. BusinessService "Comprar hospedaje" (inside E7)
E11. Grouping "Procesos de negocio"
E12. BusinessProcess "Proceso compra de paquetes" (inside E11)
E13. BusinessProcess "Facturación" (inside E11)
E14. BusinessProcess "Verificar medio de pago" (inside E12)
E15. BusinessProcess "Comprar paquete" (inside E12)
E16. BusinessProcess "Pagar boletas evento" (inside E12)
E17. BusinessProcess "Pagar hospedaje" (inside E12)
E18. BusinessProcess "Pagar transporte" (inside E12)
E19. Grouping "Servicios de aplicación"
E20. ApplicationProcess "Comprar paquete" (inside E19)
E21. ApplicationService "Agregar orden a sistema de contabilidad" (inside E20)
E22. ApplicationService "Servicios Productos" (inside E20)
E23. ApplicationService "Verificar cupo tarjeta Sync" (inside E20)
E24. ApplicationService "Crear orden" (inside E20)
E25. ApplicationService "Actualizar orden" (inside E20)
E26. ApplicationService "Generar factura" (inside E20)
E27. ApplicationService "Asociacion de productos" (inside E22)
E28. ApplicationService "Agregar pago a sistema de contabilidad" (inside E20)
E29. ApplicationService "Servicios clientes" (inside E20)
E30. ApplicationService "Servicios Creacion de convenios" (inside E20)
E31. ApplicationService "Validar cliente" (inside E29)
E32. ApplicationService "Mock Verificar" (inside E20)
E33. ApplicationService "Realizar Reservas" (inside E30)
E34. ApplicationService "Notificar Cliente" (inside E29)
E35. ApplicationService "Mock proveedor" (inside E20)
E36. ApplicationService "Mock proveedor 2" (inside E20)

Relationships:
R1. Assignment from E2 to E4
R2. Assignment from E3 to E5
R3. Serving from E7 to E4
R4. Serving from E7 to E5
R5. Realization from E12 to E10
R6. Triggering from E12 to E13
R7. Serving from E20 to E12
R8. Serving from E20 to E13
R9. Flow from E23 to E32
R10. Flow from E23 to E24
R11. Flow from E24 to E27
R12. Flow from E25 to E26
R13. Flow from E33 to E35
R14. Flow from E33 to E36
R15. Flow from E26 to E34
R16. Flow from E26 to E21
R17. Flow from E26 to E28
R18. Flow from E27 to E33
R19. Flow from E27 to E25
