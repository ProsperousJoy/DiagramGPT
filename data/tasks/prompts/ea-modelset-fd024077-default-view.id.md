Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 5 hubungan.
Judul: Default View

Elemen:
E1. ApplicationProcess "Peticiones de cliente a APIs"
E2. Artifact "Logs"
E3. ApplicationService "Servicio de consulta de Logs"
E4. TechnologyProcess "Creación de logs en WSO2"
E5. ApplicationProcess "Peticiones de APIs MID"
E6. ApplicationProcess "Peticiones de APIs CRUD"

Hubungan:
R1. Realization dari E2 ke E4
R2. Serving dari E2 ke E3
R3. Triggering dari E1 ke E4
R4. Triggering dari E5 ke E4
R5. Triggering dari E6 ke E4
