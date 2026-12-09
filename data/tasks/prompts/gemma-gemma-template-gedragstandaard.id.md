Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: Template gedragstandaard

Elemen:
E1. ApplicationComponent "Archiefportaalcomponent"
E2. ApplicationComponent "Mijngemeentecomponent"
E3. Grouping "Eindproduct"
E4. Constraint "Digitoegankelijk"
E5. Constraint "EN 301 549 versie 2.1.2 (WCAG 2.1)"

Hubungan:
R1. Specialization dari E5 ke E4
R2. Aggregation dari E3 ke E4
R3. Realization dari E1 ke E4 "Verplicht"
R4. Realization dari E2 ke E4 "Verplicht"
