Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 16 hubungan.
Judul: Archi-to-QualiWare Export-Import Process

Elemen:
E1. Label "Diagram Audience: EA Team (SAS) Diagram Purpose: For discussion purposes only (e.g. SAS' EA Playbook)"
E2. Label "Enterprise Architecture Team SAS Process: Exporting from Archi Diagrams, Importing Into QualiWare X"
E3. Label "DRAFT"
E4. Label "v0.1.2021110"
E5. Representation "ArchiMate 3.1 Notation (Representation)"
E6. BusinessCollaboration "ESDC EA Content Creation"
E7. Node "QualiWare On Premises"
E8. TechnologyInterface "QualiWare QLM" (di dalam E7)
E9. SystemSoftware "QualiWare 10.4" (di dalam E7)
E10. Device "SAVE-D"
E11. BusinessRole "Solution Architecture" (di dalam E6)
E12. Node "github.com"
E13. SystemSoftware "Archi 4.9.1"
E14. Product "*.archimate Files"
E15. TechnologyInterface "Github Desktop for Windows 2.9.4"
E16. SystemSoftware "Github Repository" (di dalam E12)
E17. Product "Exported *.XML File"
E18. BusinessProcess "1. [Archi] Prepare *.archimate File For Export"
E19. BusinessProcess "2. [Archi] Export *.XML File"
E20. BusinessProcess "3. [QLM] Tools, Import ArchiMate File"
E21. BusinessProcess "4. [QLM] Update / Modify Imported Views"
E22. BusinessProcess "5. [QLM] Publish New Content"
E23. BusinessProcess "6. [QLM] Promote New Content To Base"

Hubungan:
R1. Flow dari E6 ke E10
R2. Flow dari E11 ke E13
R3. Flow dari E10 ke E8
R4. Association dari E5 ke E6
R5. Serving dari E15 ke E12
R6. Flow dari E13 ke E14
R7. Flow dari E14 ke E15
R8. Association dari E14 ke E18
R9. Triggering dari E18 ke E19
R10. Triggering dari E19 ke E20
R11. Flow dari E19 ke E17
R12. Triggering dari E20 ke E21
R13. Association dari E20 ke E17
R14. Triggering dari E21 ke E22
R15. Triggering dari E22 ke E23
R16. Flow dari E17 ke E8
