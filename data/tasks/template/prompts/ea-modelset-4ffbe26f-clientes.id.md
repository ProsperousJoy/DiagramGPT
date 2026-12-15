Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 7 hubungan.
Judul: Clientes

Elemen:
E1. Grouping "Roles y actores"
E2. BusinessActor "Cliente" (di dalam E1)
E3. BusinessRole "Cliente nuevo" (di dalam E1)
E4. Grouping "Servicios de negocio"
E5. BusinessService "Registrar cliente" (di dalam E4)
E6. BusinessService "Crear cliente" (di dalam E5)
E7. BusinessService "Clasificar cliente" (di dalam E5)
E8. Grouping "Procesos de negocio"
E9. BusinessProcess "Proceso de registro de clientes nuevos" (di dalam E8)
E10. BusinessProcess "Crear cliente nuevo" (di dalam E9)
E11. BusinessProcess "Crear datos adicionales de ubicacion" (di dalam E9)
E12. BusinessProcess "Clasificar cliente segun sus datos" (di dalam E9)
E13. BusinessProcess "Notificar creacion de cliente" (di dalam E9)
E14. Grouping "Servicios de aplicación"
E15. ApplicationProcess "Registrar cliente" (di dalam E14)
E16. ApplicationService "Validar cliente" (di dalam E15)
E17. ApplicationService "Crear Cliente" (di dalam E15)
E18. ApplicationService "Clasificar cliente" (di dalam E15)
E19. ApplicationService "Notificar Cliente" (di dalam E15)

Hubungan:
R1. Assignment dari E2 ke E3
R2. Serving dari E5 ke E3
R3. Realization dari E9 ke E5
R4. Serving dari E15 ke E9
R5. Flow dari E16 ke E17
R6. Flow dari E17 ke E18
R7. Flow dari E18 ke E19
