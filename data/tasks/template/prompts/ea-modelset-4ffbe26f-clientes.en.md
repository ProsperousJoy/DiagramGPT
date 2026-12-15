Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 7 relationships.
Title: Clientes

Elements:
E1. Grouping "Roles y actores"
E2. BusinessActor "Cliente" (inside E1)
E3. BusinessRole "Cliente nuevo" (inside E1)
E4. Grouping "Servicios de negocio"
E5. BusinessService "Registrar cliente" (inside E4)
E6. BusinessService "Crear cliente" (inside E5)
E7. BusinessService "Clasificar cliente" (inside E5)
E8. Grouping "Procesos de negocio"
E9. BusinessProcess "Proceso de registro de clientes nuevos" (inside E8)
E10. BusinessProcess "Crear cliente nuevo" (inside E9)
E11. BusinessProcess "Crear datos adicionales de ubicacion" (inside E9)
E12. BusinessProcess "Clasificar cliente segun sus datos" (inside E9)
E13. BusinessProcess "Notificar creacion de cliente" (inside E9)
E14. Grouping "Servicios de aplicación"
E15. ApplicationProcess "Registrar cliente" (inside E14)
E16. ApplicationService "Validar cliente" (inside E15)
E17. ApplicationService "Crear Cliente" (inside E15)
E18. ApplicationService "Clasificar cliente" (inside E15)
E19. ApplicationService "Notificar Cliente" (inside E15)

Relationships:
R1. Assignment from E2 to E3
R2. Serving from E5 to E3
R3. Realization from E9 to E5
R4. Serving from E15 to E9
R5. Flow from E16 to E17
R6. Flow from E17 to E18
R7. Flow from E18 to E19
