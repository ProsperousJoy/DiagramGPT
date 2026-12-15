Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: Template gedragstandaard

Elements:
E1. ApplicationComponent "Archiefportaalcomponent"
E2. ApplicationComponent "Mijngemeentecomponent"
E3. Grouping "Eindproduct"
E4. Constraint "Digitoegankelijk"
E5. Constraint "EN 301 549 versie 2.1.2 (WCAG 2.1)"

Relationships:
R1. Specialization from E5 to E4
R2. Aggregation from E3 to E4
R3. Realization from E1 to E4 "Verplicht"
R4. Realization from E2 to E4 "Verplicht"
