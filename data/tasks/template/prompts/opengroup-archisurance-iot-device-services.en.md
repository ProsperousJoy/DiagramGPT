Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 6 relationships.
Title: IoT Device Services

Elements:
E1. Equipment "IoT Device"
E2. Grouping "Communication"
E3. TechnologyService "Device Registration Service" (inside E2)
E4. Node "Data Acquisition Gateway"
E5. TechnologyFunction "Data Acquisition" (inside E4)
E6. TechnologyService "Device Operation Service" (inside E2)
E7. TechnologyInterface "REST API"
E8. SystemSoftware "Container" (inside E4)
E9. TechnologyService "Notification Service" (inside E2)
E10. TechnologyService "PaaS Services"

Relationships:
R1. Serving from E2 to E1
R2. Composition from E4 to E7
R3. Assignment from E8 to E5
R4. Realization from E5 to E2
R5. Assignment from E7 to E2
R6. Serving from E10 to E4
