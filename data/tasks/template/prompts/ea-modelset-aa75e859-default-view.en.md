Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 11 relationships.
Title: Default View

Elements:
E1. ApplicationComponent "Container Shop"
E2. ApplicationComponent "ERP FI"
E3. ApplicationComponent "ERP MM"
E4. ApplicationComponent "Container DB"
E5. ApplicationComponent "Docker Plattform"
E6. ApplicationComponent "ERP"
E7. SystemSoftware "Operating System"
E8. SystemSoftware "Operating System"
E9. Device "HW A"
E10. Device "HW B"
E11. Node "Rack"

Relationships:
R1. Serving from E10 to E8
R2. Serving from E9 to E7
R3. Serving from E11 to E9
R4. Serving from E11 to E10
R5. Serving from E5 to E1
R6. Serving from E5 to E4
R7. Serving from E7 to E5
R8. Serving from E4 to E1
R9. Serving from E8 to E6
R10. Serving from E6 to E3
R11. Serving from E6 to E2
