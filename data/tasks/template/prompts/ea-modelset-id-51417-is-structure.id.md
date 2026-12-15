Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 16 hubungan.
Judul: IS structure

Elemen:
E1. BusinessService "Business Service"
E2. BusinessFunction "Business Function"
E3. Label "Doet één ding en doet dat volledig."
E4. ApplicationService "Application Service"
E5. Label "Aanspreekbaar door gebruikers, vaak via een URL. Realiseert niet-functionele eisen."
E6. ApplicationComponent "Pod"
E7. Label "Een pod is een zelfstandig gedeployde hoeveelheid software, die draait op één computer binnen vooraf gedefinieerde grenzen."
E8. ApplicationComponent "Container" (di dalam E6)
E9. Label "Een container is een geisoleerde VM, zonder eigen persistente opslag."
E10. TechnologyService "Kubernetes platform"

Hubungan:
R1. Association dari E2 ke E1
R2. Association dari E2 ke E1
R3. Association dari E2 ke E1
R4. Association dari E4 ke E2
R5. Association dari E4 ke E2
R6. Association dari E4 ke E2
R7. Association dari E6 ke E4
R8. Association dari E6 ke E4
R9. Association dari E6 ke E4
R10. Association dari E6 ke E4
R11. Association dari E6 ke E4
R12. Association dari E10 ke E6
R13. Association dari E10 ke E6
R14. Association dari E10 ke E6
R15. Association dari E10 ke E6
R16. Association dari E10 ke E6
