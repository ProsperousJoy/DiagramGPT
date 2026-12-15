Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 11 hubungan.
Judul: Propuesta

Elemen:
E1. Node "servidor del cliente"
E2. ApplicationService "Cliente js" (di dalam E1)
E3. Node "Servidor WSO2"
E4. ApplicationService "Identity WSO2" (di dalam E3)
E5. ApplicationService "API Manager" (di dalam E3)
E6. Node "servidor api golang"
E7. ApplicationComponent "notificaciones_lib" (di dalam E6)
E8. Node "Servidor ws"
E9. ApplicationService "API's (crud o mid)" (di dalam E6)
E10. ApplicationService "Servicio websocket notificación" (di dalam E8)
E11. Node "Servidor api configuracion"
E12. ApplicationService "API CRUD configuración" (di dalam E11)
E13. Node "Servidor Postgres"
E14. Node "Servidor BD WSO2"
E15. Artifact "Schema Configuracion" (di dalam E13)
E16. Artifact "Schema API" (di dalam E13)

Hubungan:
R1. Triggering dari E7 ke E10
R2. Triggering dari E7 ke E12
R3. Triggering dari E9 ke E7
R4. Association dari E9 ke E16
R5. Triggering dari E10 ke E12
R6. Flow dari E10 ke E5
R7. Association dari E11 ke E15
R8. Association dari E3 ke E14
R9. Association dari E4 ke E5
R10. Triggering dari E5 ke E2
R11. Triggering dari E2 ke E4
