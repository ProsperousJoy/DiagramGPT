Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 27 relationships.
Title: Toelichting toegankelijkheid

Elements:
E1. ApplicationComponent "Meldingen openbare ruimtecomponent"
E2. ApplicationComponent "Afsprakenbeheercomponent"
E3. ApplicationComponent "Cocreatiecomponent"
E4. ApplicationComponent "Buurtmarktplaatscomponent"
E5. ApplicationComponent "Zelfdiagnosecomponent"
E6. ApplicationComponent "Intranetcomponent"
E7. Constraint "Digitoegankelijk"
E8. ApplicationComponent "Klantgeleidingcomponent"
E9. Constraint "Digitoegankelijk versie 1.1.2" (inside E7)
E10. ApplicationComponent "Open-data-portaalcomponent"
E11. Constraint "Webrichtlijnen versie 2 (WRv2)" (inside E7)
E12. ApplicationComponent "E-formulieren publicatie-en-beheercomponent"
E13. Constraint "EN 301 549 versie 2.1.2 (WCAG 2.1)" (inside E7)
E14. ApplicationComponent "Webcontentpublicatie- en beheercomponent"
E15. Constraint "Webrichtlijnen versie 1 (WRv1)" (inside E7)
E16. ApplicationComponent "Mijngemeentecomponent"
E17. ApplicationComponent "Archiefportaalcomponent"
E18. ApplicationComponent "Onlinebetalingcomponent"
E19. ApplicationComponent "Ideeëncomponent"
E20. Constraint "EPUB"
E21. ApplicationComponent "Archiefregistratiecomponent"
E22. Grouping "Eindproduct"
E23. Constraint "EPUB 3.2" (inside E20)
E24. ApplicationComponent "Archiefbeheercomponent"
E25. ApplicationComponent "Outputmanagementcomponent"
E26. ApplicationComponent "Documentcreatiecomponent"
E27. Constraint "PDF/UA"
E28. Constraint "PDF/UA (ISO14289-1:2015)" (inside E27)
E29. ApplicationComponent "Documentbeheercomponent"

Relationships:
R1. Realization from E3 to E7 "Verplicht"
R2. Realization from E4 to E7 "Verplicht"
R3. Realization from E5 to E7 "Verplicht"
R4. Realization from E6 to E7 "Verplicht"
R5. Realization from E8 to E7 "Verplicht"
R6. Realization from E10 to E7 "Verplicht"
R7. Realization from E12 to E7 "Verplicht"
R8. Realization from E14 to E7 "Verplicht"
R9. Realization from E16 to E7 "Verplicht"
R10. Realization from E17 to E7 "Verplicht"
R11. Realization from E18 to E7 "Verplicht"
R12. Aggregation from E22 to E7
R13. Aggregation from E22 to E27
R14. Aggregation from E22 to E20
R15. Realization from E19 to E7 "Verplicht"
R16. Realization from E21 to E20 "Aanbevolen"
R17. Realization from E21 to E27 "Aanbevolen"
R18. Realization from E24 to E27 "Aanbevolen"
R19. Realization from E24 to E20 "Aanbevolen"
R20. Realization from E25 to E27 "Aanbevolen"
R21. Realization from E25 to E20 "Aanbevolen"
R22. Realization from E26 to E27 "Aanbevolen"
R23. Realization from E26 to E20 "Aanbevolen"
R24. Realization from E29 to E27 "Aanbevolen"
R25. Realization from E29 to E20 "Aanbevolen"
R26. Realization from E2 to E7 "Verplicht"
R27. Realization from E1 to E7 "Verplicht"
