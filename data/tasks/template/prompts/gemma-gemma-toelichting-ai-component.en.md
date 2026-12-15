Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 1 relationships.
Title: Toelichting AI-component

Elements:
E1. Grouping "Eindproduct"
E2. Constraint "AI-verordening" (inside E1)
E3. Constraint "AI-verordening (Actueel)" (inside E2)
E4. Grouping "Gedeelde generieke applicatieservices"
E5. ApplicationService "Kunstmatige intelligentie" (inside E4)
E6. ApplicationComponent "AI-component" (inside E5)

Relationships:
R1. Realization from E6 to E2 "Verplicht"
