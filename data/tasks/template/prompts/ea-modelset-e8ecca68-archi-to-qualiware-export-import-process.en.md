Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 16 relationships.
Title: Archi-to-QualiWare Export-Import Process

Elements:
E1. Label "Diagram Audience: EA Team (SAS) Diagram Purpose: For discussion purposes only (e.g. SAS' EA Playbook)"
E2. Label "Enterprise Architecture Team SAS Process: Exporting from Archi Diagrams, Importing Into QualiWare X"
E3. Label "DRAFT"
E4. Label "v0.1.2021110"
E5. Representation "ArchiMate 3.1 Notation (Representation)"
E6. BusinessCollaboration "ESDC EA Content Creation"
E7. Node "QualiWare On Premises"
E8. TechnologyInterface "QualiWare QLM" (inside E7)
E9. SystemSoftware "QualiWare 10.4" (inside E7)
E10. Device "SAVE-D"
E11. BusinessRole "Solution Architecture" (inside E6)
E12. Node "github.com"
E13. SystemSoftware "Archi 4.9.1"
E14. Product "*.archimate Files"
E15. TechnologyInterface "Github Desktop for Windows 2.9.4"
E16. SystemSoftware "Github Repository" (inside E12)
E17. Product "Exported *.XML File"
E18. BusinessProcess "1. [Archi] Prepare *.archimate File For Export"
E19. BusinessProcess "2. [Archi] Export *.XML File"
E20. BusinessProcess "3. [QLM] Tools, Import ArchiMate File"
E21. BusinessProcess "4. [QLM] Update / Modify Imported Views"
E22. BusinessProcess "5. [QLM] Publish New Content"
E23. BusinessProcess "6. [QLM] Promote New Content To Base"

Relationships:
R1. Flow from E6 to E10
R2. Flow from E11 to E13
R3. Flow from E10 to E8
R4. Association from E5 to E6
R5. Serving from E15 to E12
R6. Flow from E13 to E14
R7. Flow from E14 to E15
R8. Association from E14 to E18
R9. Triggering from E18 to E19
R10. Triggering from E19 to E20
R11. Flow from E19 to E17
R12. Triggering from E20 to E21
R13. Association from E20 to E17
R14. Triggering from E21 to E22
R15. Triggering from E22 to E23
R16. Flow from E17 to E8
