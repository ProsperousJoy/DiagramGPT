Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 11 relationships.
Title: Product Capability Diagram

Elements:
E1. Capability "Product"
E2. Capability "Product Management & Design"
E3. BusinessProcess "Product Process"
E4. BusinessProcess "Define Strategy, Objectives & Methods" (inside E3)
E5. BusinessProcess "Product & Service Design" (inside E3)
E6. BusinessProcess "Product Development" (inside E3)
E7. BusinessProcess "Overview Product Quality" (inside E3)
E8. BusinessProcess "Manage Customer Experience" (inside E3)

Relationships:
R1. Composition from E1 to E2
R2. Realization from E3 to E1
R3. Triggering from E4 to E5
R4. Realization from E4 to E2
R5. Triggering from E5 to E6
R6. Realization from E5 to E2
R7. Triggering from E6 to E8
R8. Realization from E6 to E2
R9. Triggering from E8 to E7
R10. Realization from E8 to E2
R11. Realization from E7 to E2
