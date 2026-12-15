Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 8 relationships.
Title: IT Security Model

Elements:
E1. Label "IT Security Model - Subject domain: IT Security - Suggested Usage: SA&A, security assessments - Conformed to: GC policy instruments particularly GC ITSG-33 and HTRA"
E2. Resource "Asset"
E3. Grouping "Recommended Security Control (SA&A process)"
E4. TechnologyService "Technical Security Control" (inside E3)
E5. TechnologyService "Operational Security Control" (inside E3)
E6. BusinessService "Management Security Controls" (inside E3)
E7. Value "Asset Value"
E8. Assessment "Vulnerability"
E9. BusinessService "Business Service"
E10. Assessment "IT Security Risk"
E11. BusinessActor "Threat Agent"
E12. Assessment "Threat"

Relationships:
R1. Association with isDirected=true from E11 to E12 "pose"
R2. Influence from E8 to E10
R3. Influence from E7 to E10
R4. Association with isDirected=true from E12 to E8 "exploit"
R5. Influence from E12 to E10
R6. Influence from E3 to E10
R7. Association with isDirected=true from E2 to E8 "has"
R8. Association with isDirected=true from E2 to E7 "has"
