Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 8 hubungan.
Judul: IT Security Model

Elemen:
E1. Label "IT Security Model - Subject domain: IT Security - Suggested Usage: SA&A, security assessments - Conformed to: GC policy instruments particularly GC ITSG-33 and HTRA"
E2. Resource "Asset"
E3. Grouping "Recommended Security Control (SA&A process)"
E4. TechnologyService "Technical Security Control" (di dalam E3)
E5. TechnologyService "Operational Security Control" (di dalam E3)
E6. BusinessService "Management Security Controls" (di dalam E3)
E7. Value "Asset Value"
E8. Assessment "Vulnerability"
E9. BusinessService "Business Service"
E10. Assessment "IT Security Risk"
E11. BusinessActor "Threat Agent"
E12. Assessment "Threat"

Hubungan:
R1. Association dengan isDirected=true dari E11 ke E12 "pose"
R2. Influence dari E8 ke E10
R3. Influence dari E7 ke E10
R4. Association dengan isDirected=true dari E12 ke E8 "exploit"
R5. Influence dari E12 ke E10
R6. Influence dari E3 ke E10
R7. Association dengan isDirected=true dari E2 ke E8 "has"
R8. Association dengan isDirected=true dari E2 ke E7 "has"
