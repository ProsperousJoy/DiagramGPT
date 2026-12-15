Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 7 relationships.
Title: Actual

Elements:
E1. Node "servidor del cliente"
E2. ApplicationService "Cliente js" (inside E1)
E3. Node "servidor api golang"
E4. ApplicationComponent "notificaciones_lib" (inside E3)
E5. Node "Servidor ws"
E6. ApplicationService "API's (crud o mid)" (inside E3)
E7. ApplicationService "Servicio websocket notificación" (inside E5)
E8. Node "Servidor api configuracion"
E9. ApplicationService "API CRUD configuración" (inside E8)
E10. Node "Servidor Postgres"
E11. Artifact "Schema Configuracion" (inside E10)
E12. Artifact "Schema API" (inside E10)

Relationships:
R1. Triggering from E4 to E7
R2. Triggering from E4 to E9
R3. Triggering from E6 to E4
R4. Association from E6 to E12
R5. Triggering from E7 to E9
R6. Triggering from E7 to E2
R7. Association from E8 to E11
