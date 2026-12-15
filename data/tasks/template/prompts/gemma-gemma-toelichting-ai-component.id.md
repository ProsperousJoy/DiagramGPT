Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 1 hubungan.
Judul: Toelichting AI-component

Elemen:
E1. Grouping "Eindproduct"
E2. Constraint "AI-verordening" (di dalam E1)
E3. Constraint "AI-verordening (Actueel)" (di dalam E2)
E4. Grouping "Gedeelde generieke applicatieservices"
E5. ApplicationService "Kunstmatige intelligentie" (di dalam E4)
E6. ApplicationComponent "AI-component" (di dalam E5)

Hubungan:
R1. Realization dari E6 ke E2 "Verplicht"
