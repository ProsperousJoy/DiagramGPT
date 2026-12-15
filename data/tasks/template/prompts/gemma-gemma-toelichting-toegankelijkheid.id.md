Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 27 hubungan.
Judul: Toelichting toegankelijkheid

Elemen:
E1. ApplicationComponent "Meldingen openbare ruimtecomponent"
E2. ApplicationComponent "Afsprakenbeheercomponent"
E3. ApplicationComponent "Cocreatiecomponent"
E4. ApplicationComponent "Buurtmarktplaatscomponent"
E5. ApplicationComponent "Zelfdiagnosecomponent"
E6. ApplicationComponent "Intranetcomponent"
E7. Constraint "Digitoegankelijk"
E8. ApplicationComponent "Klantgeleidingcomponent"
E9. Constraint "Digitoegankelijk versie 1.1.2" (di dalam E7)
E10. ApplicationComponent "Open-data-portaalcomponent"
E11. Constraint "Webrichtlijnen versie 2 (WRv2)" (di dalam E7)
E12. ApplicationComponent "E-formulieren publicatie-en-beheercomponent"
E13. Constraint "EN 301 549 versie 2.1.2 (WCAG 2.1)" (di dalam E7)
E14. ApplicationComponent "Webcontentpublicatie- en beheercomponent"
E15. Constraint "Webrichtlijnen versie 1 (WRv1)" (di dalam E7)
E16. ApplicationComponent "Mijngemeentecomponent"
E17. ApplicationComponent "Archiefportaalcomponent"
E18. ApplicationComponent "Onlinebetalingcomponent"
E19. ApplicationComponent "Ideeëncomponent"
E20. Constraint "EPUB"
E21. ApplicationComponent "Archiefregistratiecomponent"
E22. Grouping "Eindproduct"
E23. Constraint "EPUB 3.2" (di dalam E20)
E24. ApplicationComponent "Archiefbeheercomponent"
E25. ApplicationComponent "Outputmanagementcomponent"
E26. ApplicationComponent "Documentcreatiecomponent"
E27. Constraint "PDF/UA"
E28. Constraint "PDF/UA (ISO14289-1:2015)" (di dalam E27)
E29. ApplicationComponent "Documentbeheercomponent"

Hubungan:
R1. Realization dari E3 ke E7 "Verplicht"
R2. Realization dari E4 ke E7 "Verplicht"
R3. Realization dari E5 ke E7 "Verplicht"
R4. Realization dari E6 ke E7 "Verplicht"
R5. Realization dari E8 ke E7 "Verplicht"
R6. Realization dari E10 ke E7 "Verplicht"
R7. Realization dari E12 ke E7 "Verplicht"
R8. Realization dari E14 ke E7 "Verplicht"
R9. Realization dari E16 ke E7 "Verplicht"
R10. Realization dari E17 ke E7 "Verplicht"
R11. Realization dari E18 ke E7 "Verplicht"
R12. Aggregation dari E22 ke E7
R13. Aggregation dari E22 ke E27
R14. Aggregation dari E22 ke E20
R15. Realization dari E19 ke E7 "Verplicht"
R16. Realization dari E21 ke E20 "Aanbevolen"
R17. Realization dari E21 ke E27 "Aanbevolen"
R18. Realization dari E24 ke E27 "Aanbevolen"
R19. Realization dari E24 ke E20 "Aanbevolen"
R20. Realization dari E25 ke E27 "Aanbevolen"
R21. Realization dari E25 ke E20 "Aanbevolen"
R22. Realization dari E26 ke E27 "Aanbevolen"
R23. Realization dari E26 ke E20 "Aanbevolen"
R24. Realization dari E29 ke E27 "Aanbevolen"
R25. Realization dari E29 ke E20 "Aanbevolen"
R26. Realization dari E2 ke E7 "Verplicht"
R27. Realization dari E1 ke E7 "Verplicht"
