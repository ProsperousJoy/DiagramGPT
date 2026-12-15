Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 11 relationships.
Title: Propuesta

Elements:
E1. Node "servidor del cliente"
E2. ApplicationService "Cliente js" (inside E1)
E3. Node "Servidor WSO2"
E4. ApplicationService "Identity WSO2" (inside E3)
E5. ApplicationService "API Manager" (inside E3)
E6. Node "servidor api golang"
E7. ApplicationComponent "notificaciones_lib" (inside E6)
E8. Node "Servidor ws"
E9. ApplicationService "API's (crud o mid)" (inside E6)
E10. ApplicationService "Servicio websocket notificación" (inside E8)
E11. Node "Servidor api configuracion"
E12. ApplicationService "API CRUD configuración" (inside E11)
E13. Node "Servidor Postgres"
E14. Node "Servidor BD WSO2"
E15. Artifact "Schema Configuracion" (inside E13)
E16. Artifact "Schema API" (inside E13)

Relationships:
R1. Triggering from E7 to E10
R2. Triggering from E7 to E12
R3. Triggering from E9 to E7
R4. Association from E9 to E16
R5. Triggering from E10 to E12
R6. Flow from E10 to E5
R7. Association from E11 to E15
R8. Association from E3 to E14
R9. Association from E4 to E5
R10. Triggering from E5 to E2
R11. Triggering from E2 to E4
