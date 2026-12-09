Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 5 relationships.
Title: Default View

Elements:
E1. ApplicationProcess "Peticiones de cliente a APIs"
E2. Artifact "Logs"
E3. ApplicationService "Servicio de consulta de Logs"
E4. TechnologyProcess "Creación de logs en WSO2"
E5. ApplicationProcess "Peticiones de APIs MID"
E6. ApplicationProcess "Peticiones de APIs CRUD"

Relationships:
R1. Realization from E2 to E4
R2. Serving from E2 to E3
R3. Triggering from E1 to E4
R4. Triggering from E5 to E4
R5. Triggering from E6 to E4
