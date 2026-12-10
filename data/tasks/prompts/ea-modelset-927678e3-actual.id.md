Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 7 hubungan.
Judul: Actual

Elemen:
E1. Node "servidor del cliente"
E2. ApplicationService "Cliente js" (di dalam E1)
E3. Node "servidor api golang"
E4. ApplicationComponent "notificaciones_lib" (di dalam E3)
E5. Node "Servidor ws"
E6. ApplicationService "API's (crud o mid)" (di dalam E3)
E7. ApplicationService "Servicio websocket notificación" (di dalam E5)
E8. Node "Servidor api configuracion"
E9. ApplicationService "API CRUD configuración" (di dalam E8)
E10. Node "Servidor Postgres"
E11. Artifact "Schema Configuracion" (di dalam E10)
E12. Artifact "Schema API" (di dalam E10)

Hubungan:
R1. Triggering dari E4 ke E7
R2. Triggering dari E4 ke E9
R3. Triggering dari E6 ke E4
R4. Association dari E6 ke E12
R5. Triggering dari E7 ke E9
R6. Triggering dari E7 ke E2
R7. Association dari E8 ke E11
