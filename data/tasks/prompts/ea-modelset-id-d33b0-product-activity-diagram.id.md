Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 20 hubungan.
Judul: Product Activity Diagram

Elemen:
E1. Artifact "Product Strategy Documentation"
E2. Artifact "Corporate Design"
E3. Artifact "Product Data and Requirements"
E4. Artifact "Customer Experience Report"
E5. Artifact "Market Information"
E6. BusinessProcess "Product Process"
E7. BusinessProcess "Define Strategy, Objectives & Methods" (di dalam E6)
E8. BusinessProcess "Product & Service Design" (di dalam E6)
E9. BusinessProcess "Product Development" (di dalam E6)
E10. BusinessProcess "Overview Product Quality" (di dalam E6)
E11. BusinessProcess "Manage Customer Experience" (di dalam E6)
E12. Artifact "Product & Service Description"
E13. Artifact "Customer Experience Design"
E14. Artifact "Customer Experience Guidelines"
E15. Artifact "Offering"
E16. Artifact "Product Experience Design"
E17. Artifact "Product Management"
E18. Artifact "Systems Data"
E19. Artifact "Ancillary Services Report"

Hubungan:
R1. Access dengan accessType=Read dari E7 ke E1
R2. Access dengan accessType=Read dari E7 ke E3
R3. Access dengan accessType=Read dari E7 ke E5
R4. Access dengan accessType=Write dari E7 ke E13
R5. Access dengan accessType=Write dari E7 ke E16
R6. Triggering dari E7 ke E8
R7. Triggering dari E8 ke E9
R8. Access dengan accessType=Write dari E8 ke E15
R9. Access dengan accessType=Read dari E8 ke E2
R10. Triggering dari E9 ke E11
R11. Access dengan accessType=Read dari E9 ke E15
R12. Access dengan accessType=Write dari E9 ke E17
R13. Access dengan accessType=Write dari E9 ke E12
R14. Triggering dari E11 ke E10
R15. Access dengan accessType=Read dari E11 ke E12
R16. Access dengan accessType=Write dari E11 ke E14
R17. Access dengan accessType=Read dari E10 ke E14
R18. Access dengan accessType=Read dari E10 ke E4
R19. Access dengan accessType=Write dari E10 ke E18
R20. Access dengan accessType=Write dari E10 ke E19
