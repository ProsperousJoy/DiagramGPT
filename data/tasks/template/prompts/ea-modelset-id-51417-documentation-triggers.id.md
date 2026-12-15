Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 10 hubungan.
Judul: Documentation triggers

Elemen:
E1. ApplicationEvent "docker compose up -d --build"
E2. Location "Container"
E3. Location "https://AmpersandTarski.github.io"
E4. ApplicationService "Ampersand documentation site" (di dalam E3)
E5. DataObject "Copy of documentation source code" (di dalam E2)
E6. ApplicationService "Docusaurus"
E7. ApplicationEvent "docker build . -t documentation"
E8. Location "Github: ampersandtarski"
E9. Node "Ampersand" (di dalam E8)
E10. Node "AmpersandTarski.github.io" (di dalam E8)
E11. Node "TheToolsWeUse" (di dalam E8)
E12. DataObject "DeployToPages.yml" (di dalam E10)
E13. ApplicationFunction "triggerDocsUpdate.yml" (di dalam E9)
E14. DataObject "docusaurus.config.js" (di dalam E10)
E15. Node "prototype" (di dalam E8)
E16. ApplicationEvent "build documentation" (di dalam E8)

Hubungan:
R1. Flow dari E6 ke E4
R2. Triggering dari E1 ke E2
R3. Triggering dari E2 ke E6
R4. Triggering dari E9 ke E16
R5. Association dari E13 ke E12 "calls"
R6. Triggering dari E16 ke E13
R7. Association dari E12 ke E6 "calls"
R8. Association dari E12 ke E7 "calls"
R9. Association dari E14 ke E6 "config"
R10. Triggering dari E7 ke E2
