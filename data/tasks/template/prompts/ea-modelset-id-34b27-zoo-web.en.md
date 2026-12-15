Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 9 relationships.
Title: Zoo-web

Elements:
E1. BusinessActor "Everyone"
E2. ApplicationComponent "Cloudflare"
E3. Grouping "Zoo-web"
E4. ApplicationComponent "web server" (inside E3)
E5. ApplicationComponent "Let's encrypt" (inside E4)
E6. ApplicationComponent "Dokuwiki" (inside E3)
E7. ApplicationComponent "Landing static page" (inside E3)
E8. ApplicationComponent "virtual sites" (inside E4)
E9. ApplicationComponent "G.I.N.G.E.R. docs" (inside E3)
E10. ApplicationComponent "docs" (inside E3)
E11. ApplicationComponent "Portfolio page" (inside E3)
E12. ApplicationComponent "Malibu-point entry" (inside E3)
E13. ApplicationComponent "Home Assistant" (inside E3)

Relationships:
R1. Triggering from E1 to E2
R2. Triggering from E12 to E13
R3. Triggering from E4 to E6
R4. Triggering from E8 to E10
R5. Triggering from E8 to E12
R6. Triggering from E8 to E11
R7. Triggering from E8 to E7
R8. Association from E9 to E10
R9. Triggering from E2 to E4
