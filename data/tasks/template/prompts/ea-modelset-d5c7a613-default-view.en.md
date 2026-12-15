Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 13 relationships.
Title: Default View

Elements:
E1. ApplicationInteraction "Manejo de Logs en WSO2"
E2. ApplicationFunction "Generación de logs" (inside E1)
E3. ApplicationFunction "Registro de Logs" (inside E1)
E4. Node "Amazon S3"
E5. ApplicationComponent "Cliente de aplicación"
E6. ApplicationComponent "API CRUD"
E7. ApplicationComponent "API MID"
E8. Node "Amazon S3"
E9. TechnologyCollaboration "Generación de impresiones de consola"
E10. Artifact "Logs" (inside E8)
E11. TechnologyFunction "Escritura de resultado de solicitudes" (inside E9)
E12. TechnologyFunction "Interceptación de solicitudes" (inside E9)
E13. Node "Athena"
E14. Node "Amazon ECS"
E15. TechnologyInterface "Interfaz de consulta de datos"
E16. SystemSoftware "Contenedor Docker" (inside E14)
E17. SystemSoftware "Amazon CloudWatch"
E18. Node "Amazon S3"
E19. Artifact "Artifact" (inside E18)
E20. Artifact "Impresiones de consola" (inside E16)

Relationships:
R1. Serving from E8 to E13
R2. Composition from E13 to E15
R3. Triggering from E1 to E5
R4. Flow from E2 to E3
R5. Access with accessType=Write from E3 to E10
R6. Flow from E20 to E17
R7. Serving from E4 to E5
R8. Flow from E17 to E18
R9. Triggering from E18 to E13
R10. Serving from E9 to E6
R11. Serving from E9 to E7
R12. Triggering from E9 to E14
R13. Triggering from E12 to E11
