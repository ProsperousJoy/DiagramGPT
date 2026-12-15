Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 23 relationships.
Title: Agile Manifesto

Elements:
E1. Label "Manifest voor Agile Software Ontwikkeling"
E2. Label "https://agilemanifesto.org/iso/nl/manifesto.html"
E3. BusinessActor "Wij"
E4. BusinessProcess "Laten Zien Dat Er Betere Manieren Zijn Voor"
E5. BusinessFunction "Software Ontwikkeling" (inside E4)
E6. BusinessFunction "Anderen Helpen" (inside E4)
E7. BusinessRole "Software Ontwikkelaars"
E8. AndJunction "Junction"
E9. Value "Waarde"
E10. Grouping "Meer Waardevol"
E11. Grouping "Nog Steeds Waardevol"
E12. BusinessActor "Mensen" (inside E10)
E13. BusinessProcess "Processen" (inside E11)
E14. BusinessInteraction "Interacties" (inside E10)
E15. ApplicationComponent "Hulpmiddelen" (inside E11)
E16. ApplicationComponent "Werkende Software" (inside E10)
E17. Deliverable "Allesomvattende Documentatie" (inside E11)
E18. BusinessCollaboration "Samenwerken met de Klant" (inside E10)
E19. BusinessProcess "Contracton-derhandeling" (inside E11)
E20. BusinessProcess "Inspelen op Verandering" (inside E10)
E21. BusinessProcess "Volgen van een Plan" (inside E11)
E22. Meaning "Het gaat enkel om Prioriteit"

Relationships:
R1. Assignment from E3 to E7
R2. Serving from E6 to E5
R3. Influence from E6 to E8
R4. Influence from E5 to E8
R5. Assignment from E7 to E4
R6. Influence from E8 to E9 "Verkiezen"
R7. Assignment from E12 to E13
R8. Assignment from E12 to E14 "En"
R9. Realization from E16 to E14
R10. Serving from E16 to E18
R11. Triggering from E18 to E19
R12. Triggering from E18 to E20
R13. Serving from E15 to E14
R14. Realization from E15 to E13 "En"
R15. Association from E15 to E17
R16. Realization from E17 to E19
R17. Realization from E17 to E16
R18. Specialization from E21 to E20
R19. Serving from E21 to E19
R20. Composition from E9 to E10
R21. Composition from E9 to E11
R22. Association from E22 to E10
R23. Association from E22 to E11
