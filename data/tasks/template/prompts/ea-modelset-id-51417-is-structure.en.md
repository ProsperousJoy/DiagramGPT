Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 16 relationships.
Title: IS structure

Elements:
E1. BusinessService "Business Service"
E2. BusinessFunction "Business Function"
E3. Label "Doet één ding en doet dat volledig."
E4. ApplicationService "Application Service"
E5. Label "Aanspreekbaar door gebruikers, vaak via een URL. Realiseert niet-functionele eisen."
E6. ApplicationComponent "Pod"
E7. Label "Een pod is een zelfstandig gedeployde hoeveelheid software, die draait op één computer binnen vooraf gedefinieerde grenzen."
E8. ApplicationComponent "Container" (inside E6)
E9. Label "Een container is een geisoleerde VM, zonder eigen persistente opslag."
E10. TechnologyService "Kubernetes platform"

Relationships:
R1. Association from E2 to E1
R2. Association from E2 to E1
R3. Association from E2 to E1
R4. Association from E4 to E2
R5. Association from E4 to E2
R6. Association from E4 to E2
R7. Association from E6 to E4
R8. Association from E6 to E4
R9. Association from E6 to E4
R10. Association from E6 to E4
R11. Association from E6 to E4
R12. Association from E10 to E6
R13. Association from E10 to E6
R14. Association from E10 to E6
R15. Association from E10 to E6
R16. Association from E10 to E6
