Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 10 relationships.
Title: Documentation triggers

Elements:
E1. ApplicationEvent "docker compose up -d --build"
E2. Location "Container"
E3. Location "https://AmpersandTarski.github.io"
E4. ApplicationService "Ampersand documentation site" (inside E3)
E5. DataObject "Copy of documentation source code" (inside E2)
E6. ApplicationService "Docusaurus"
E7. ApplicationEvent "docker build . -t documentation"
E8. Location "Github: ampersandtarski"
E9. Node "Ampersand" (inside E8)
E10. Node "AmpersandTarski.github.io" (inside E8)
E11. Node "TheToolsWeUse" (inside E8)
E12. DataObject "DeployToPages.yml" (inside E10)
E13. ApplicationFunction "triggerDocsUpdate.yml" (inside E9)
E14. DataObject "docusaurus.config.js" (inside E10)
E15. Node "prototype" (inside E8)
E16. ApplicationEvent "build documentation" (inside E8)

Relationships:
R1. Flow from E6 to E4
R2. Triggering from E1 to E2
R3. Triggering from E2 to E6
R4. Triggering from E9 to E16
R5. Association from E13 to E12 "calls"
R6. Triggering from E16 to E13
R7. Association from E12 to E6 "calls"
R8. Association from E12 to E7 "calls"
R9. Association from E14 to E6 "config"
R10. Triggering from E7 to E2
