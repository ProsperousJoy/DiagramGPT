Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 23 hubungan.
Judul: Agile Manifesto

Elemen:
E1. Label "Manifest voor Agile Software Ontwikkeling"
E2. Label "https://agilemanifesto.org/iso/nl/manifesto.html"
E3. BusinessActor "Wij"
E4. BusinessProcess "Laten Zien Dat Er Betere Manieren Zijn Voor"
E5. BusinessFunction "Software Ontwikkeling" (di dalam E4)
E6. BusinessFunction "Anderen Helpen" (di dalam E4)
E7. BusinessRole "Software Ontwikkelaars"
E8. AndJunction "Junction"
E9. Value "Waarde"
E10. Grouping "Meer Waardevol"
E11. Grouping "Nog Steeds Waardevol"
E12. BusinessActor "Mensen" (di dalam E10)
E13. BusinessProcess "Processen" (di dalam E11)
E14. BusinessInteraction "Interacties" (di dalam E10)
E15. ApplicationComponent "Hulpmiddelen" (di dalam E11)
E16. ApplicationComponent "Werkende Software" (di dalam E10)
E17. Deliverable "Allesomvattende Documentatie" (di dalam E11)
E18. BusinessCollaboration "Samenwerken met de Klant" (di dalam E10)
E19. BusinessProcess "Contracton-derhandeling" (di dalam E11)
E20. BusinessProcess "Inspelen op Verandering" (di dalam E10)
E21. BusinessProcess "Volgen van een Plan" (di dalam E11)
E22. Meaning "Het gaat enkel om Prioriteit"

Hubungan:
R1. Assignment dari E3 ke E7
R2. Serving dari E6 ke E5
R3. Influence dari E6 ke E8
R4. Influence dari E5 ke E8
R5. Assignment dari E7 ke E4
R6. Influence dari E8 ke E9 "Verkiezen"
R7. Assignment dari E12 ke E13
R8. Assignment dari E12 ke E14 "En"
R9. Realization dari E16 ke E14
R10. Serving dari E16 ke E18
R11. Triggering dari E18 ke E19
R12. Triggering dari E18 ke E20
R13. Serving dari E15 ke E14
R14. Realization dari E15 ke E13 "En"
R15. Association dari E15 ke E17
R16. Realization dari E17 ke E19
R17. Realization dari E17 ke E16
R18. Specialization dari E21 ke E20
R19. Serving dari E21 ke E19
R20. Composition dari E9 ke E10
R21. Composition dari E9 ke E11
R22. Association dari E22 ke E10
R23. Association dari E22 ke E11
