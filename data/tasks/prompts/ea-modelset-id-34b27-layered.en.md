Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 5 relationships.
Title: layered

Elements:
E1. BusinessActor "Everyone"
E2. BusinessRole "Portfolio website service"
E3. BusinessProcess "Show portfolio webpage" (inside E2)
E4. BusinessProcess "Send contact request" (inside E2)
E5. ApplicationService "Portfolio website"
E6. ApplicationService "Contact form handler"
E7. ApplicationComponent "Apache"
E8. ApplicationComponent "G.I.N.G.E.R."

Relationships:
R1. Assignment from E1 to E2
R2. Serving from E6 to E2
R3. Serving from E5 to E2
R4. Realization from E7 to E5
R5. Realization from E8 to E6
