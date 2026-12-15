Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 36 elemen dan 19 hubungan.
Judul: Compra

Elemen:
E1. Grouping "Roles y actores"
E2. BusinessActor "Analista de ventas" (di dalam E1)
E3. BusinessActor "Cliente" (di dalam E1)
E4. BusinessRole "Analista de ventas" (di dalam E1)
E5. BusinessRole "comprador" (di dalam E1)
E6. Grouping "Servicios de negocio"
E7. BusinessService "Comprar paquete" (di dalam E6)
E8. BusinessService "Comprar boletas evento" (di dalam E7)
E9. BusinessService "Comprar transporte" (di dalam E7)
E10. BusinessService "Comprar hospedaje" (di dalam E7)
E11. Grouping "Procesos de negocio"
E12. BusinessProcess "Proceso compra de paquetes" (di dalam E11)
E13. BusinessProcess "Facturación" (di dalam E11)
E14. BusinessProcess "Verificar medio de pago" (di dalam E12)
E15. BusinessProcess "Comprar paquete" (di dalam E12)
E16. BusinessProcess "Pagar boletas evento" (di dalam E12)
E17. BusinessProcess "Pagar hospedaje" (di dalam E12)
E18. BusinessProcess "Pagar transporte" (di dalam E12)
E19. Grouping "Servicios de aplicación"
E20. ApplicationProcess "Comprar paquete" (di dalam E19)
E21. ApplicationService "Agregar orden a sistema de contabilidad" (di dalam E20)
E22. ApplicationService "Servicios Productos" (di dalam E20)
E23. ApplicationService "Verificar cupo tarjeta Sync" (di dalam E20)
E24. ApplicationService "Crear orden" (di dalam E20)
E25. ApplicationService "Actualizar orden" (di dalam E20)
E26. ApplicationService "Generar factura" (di dalam E20)
E27. ApplicationService "Asociacion de productos" (di dalam E22)
E28. ApplicationService "Agregar pago a sistema de contabilidad" (di dalam E20)
E29. ApplicationService "Servicios clientes" (di dalam E20)
E30. ApplicationService "Servicios Creacion de convenios" (di dalam E20)
E31. ApplicationService "Validar cliente" (di dalam E29)
E32. ApplicationService "Mock Verificar" (di dalam E20)
E33. ApplicationService "Realizar Reservas" (di dalam E30)
E34. ApplicationService "Notificar Cliente" (di dalam E29)
E35. ApplicationService "Mock proveedor" (di dalam E20)
E36. ApplicationService "Mock proveedor 2" (di dalam E20)

Hubungan:
R1. Assignment dari E2 ke E4
R2. Assignment dari E3 ke E5
R3. Serving dari E7 ke E4
R4. Serving dari E7 ke E5
R5. Realization dari E12 ke E10
R6. Triggering dari E12 ke E13
R7. Serving dari E20 ke E12
R8. Serving dari E20 ke E13
R9. Flow dari E23 ke E32
R10. Flow dari E23 ke E24
R11. Flow dari E24 ke E27
R12. Flow dari E25 ke E26
R13. Flow dari E33 ke E35
R14. Flow dari E33 ke E36
R15. Flow dari E26 ke E34
R16. Flow dari E26 ke E21
R17. Flow dari E26 ke E28
R18. Flow dari E27 ke E33
R19. Flow dari E27 ke E25
