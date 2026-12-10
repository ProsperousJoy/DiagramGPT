Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 6 relationships.
Title: Solution

Elements:
E1. ApplicationService "Documentation website"
E2. ApplicationService "Mobile App"
E3. ApplicationService "Landing website"
E4. ApplicationService "Wiki"
E5. ApplicationService "Portfolio website"
E6. ApplicationComponent "Portfolio page" (inside E5)
E7. ApplicationComponent "G.I.N.G.E.R. docs" (inside E1)
E8. ApplicationComponent "docs" (inside E1)
E9. ApplicationComponent "Malibu-point entry" (inside E2)
E10. ApplicationComponent "Landing static page" (inside E3)
E11. ApplicationComponent "Dokuwiki" (inside E4)
E12. ApplicationService "Zoo-web: website infrastructure"

Relationships:
R1. Serving from E4 to E12
R2. Serving from E3 to E12
R3. Serving from E5 to E12
R4. Serving from E2 to E12
R5. Serving from E1 to E12
R6. Association from E7 to E8
