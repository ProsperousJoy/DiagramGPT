Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 4 relationships.
Title: layered

Elements:
E1. BusinessRole "Watch movies (copy)"
E2. BusinessRole "Play video games (copy)"
E3. BusinessProcess "From USB (copy)" (inside E1)
E4. BusinessProcess "On the Web (copy)" (inside E1)
E5. BusinessProcess "From DVD (copy)" (inside E1)
E6. BusinessProcess "Play retro games (copy)" (inside E2)
E7. ApplicationService "DVD Player (copy)"
E8. ApplicationService "Chromecast (copy)"
E9. ApplicationComponent "VLC (copy)"
E10. ApplicationComponent "DVD Codex (copy)"

Relationships:
R1. Serving from E8 to E1
R2. Serving from E7 to E1
R3. Realization from E9 to E7
R4. Realization from E10 to E7
