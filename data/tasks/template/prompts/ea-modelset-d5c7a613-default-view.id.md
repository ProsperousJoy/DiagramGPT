Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 13 hubungan.
Judul: Default View

Elemen:
E1. ApplicationInteraction "Manejo de Logs en WSO2"
E2. ApplicationFunction "Generación de logs" (di dalam E1)
E3. ApplicationFunction "Registro de Logs" (di dalam E1)
E4. Node "Amazon S3"
E5. ApplicationComponent "Cliente de aplicación"
E6. ApplicationComponent "API CRUD"
E7. ApplicationComponent "API MID"
E8. Node "Amazon S3"
E9. TechnologyCollaboration "Generación de impresiones de consola"
E10. Artifact "Logs" (di dalam E8)
E11. TechnologyFunction "Escritura de resultado de solicitudes" (di dalam E9)
E12. TechnologyFunction "Interceptación de solicitudes" (di dalam E9)
E13. Node "Athena"
E14. Node "Amazon ECS"
E15. TechnologyInterface "Interfaz de consulta de datos"
E16. SystemSoftware "Contenedor Docker" (di dalam E14)
E17. SystemSoftware "Amazon CloudWatch"
E18. Node "Amazon S3"
E19. Artifact "Artifact" (di dalam E18)
E20. Artifact "Impresiones de consola" (di dalam E16)

Hubungan:
R1. Serving dari E8 ke E13
R2. Composition dari E13 ke E15
R3. Triggering dari E1 ke E5
R4. Flow dari E2 ke E3
R5. Access dengan accessType=Write dari E3 ke E10
R6. Flow dari E20 ke E17
R7. Serving dari E4 ke E5
R8. Flow dari E17 ke E18
R9. Triggering dari E18 ke E13
R10. Serving dari E9 ke E6
R11. Serving dari E9 ke E7
R12. Triggering dari E9 ke E14
R13. Triggering dari E12 ke E11
