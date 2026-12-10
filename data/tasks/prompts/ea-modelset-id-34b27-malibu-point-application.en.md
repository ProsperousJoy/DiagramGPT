Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 5 relationships.
Title: Malibu Point Application

Elements:
E1. BusinessService "Malibu-Point"
E2. Grouping "Malibu Point"
E3. ApplicationComponent "Google Assistant" (inside E2)
E4. ApplicationComponent "Home Assistant" (inside E2)
E5. ApplicationComponent "Automations" (inside E4)
E6. ApplicationComponent "Integrations" (inside E4)
E7. ApplicationInteraction "Time" (inside E6)
E8. ApplicationProcess "Arriving home" (inside E5)
E9. ApplicationInteraction "Google Cast" (inside E6)
E10. ApplicationProcess "Arriving home at night" (inside E5)
E11. ApplicationInteraction "met.no" (inside E6)
E12. ApplicationInteraction "system monitor" (inside E6)
E13. ApplicationProcess "Arriving home when it's hot" (inside E5)
E14. ApplicationComponent "Glances server" (inside E2)
E15. ApplicationInteraction "speedtest" (inside E6)
E16. ApplicationInteraction "Glances integration" (inside E6)
E17. ApplicationProcess "Leaving home" (inside E5)
E18. ApplicationInteraction "generic mp4" (inside E6)
E19. ApplicationInteraction "Tuya integration" (inside E6)
E20. ApplicationComponent "WebOs" (inside E2)
E21. ApplicationProcess "Went live on twitch" (inside E5)
E22. ApplicationComponent "Lovelace" (inside E4)
E23. ApplicationComponent "Camera web server" (inside E2)
E24. ApplicationComponent "Tuya developer IOT" (inside E2)

Relationships:
R1. Realization from E1 to E2
R2. Association from E14 to E16
R3. Association from E20 to E6
R4. Association from E23 to E18
R5. Association from E24 to E19
