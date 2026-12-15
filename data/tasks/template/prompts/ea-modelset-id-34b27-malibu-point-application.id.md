Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 5 hubungan.
Judul: Malibu Point Application

Elemen:
E1. BusinessService "Malibu-Point"
E2. Grouping "Malibu Point"
E3. ApplicationComponent "Google Assistant" (di dalam E2)
E4. ApplicationComponent "Home Assistant" (di dalam E2)
E5. ApplicationComponent "Automations" (di dalam E4)
E6. ApplicationComponent "Integrations" (di dalam E4)
E7. ApplicationInteraction "Time" (di dalam E6)
E8. ApplicationProcess "Arriving home" (di dalam E5)
E9. ApplicationInteraction "Google Cast" (di dalam E6)
E10. ApplicationProcess "Arriving home at night" (di dalam E5)
E11. ApplicationInteraction "met.no" (di dalam E6)
E12. ApplicationInteraction "system monitor" (di dalam E6)
E13. ApplicationProcess "Arriving home when it's hot" (di dalam E5)
E14. ApplicationComponent "Glances server" (di dalam E2)
E15. ApplicationInteraction "speedtest" (di dalam E6)
E16. ApplicationInteraction "Glances integration" (di dalam E6)
E17. ApplicationProcess "Leaving home" (di dalam E5)
E18. ApplicationInteraction "generic mp4" (di dalam E6)
E19. ApplicationInteraction "Tuya integration" (di dalam E6)
E20. ApplicationComponent "WebOs" (di dalam E2)
E21. ApplicationProcess "Went live on twitch" (di dalam E5)
E22. ApplicationComponent "Lovelace" (di dalam E4)
E23. ApplicationComponent "Camera web server" (di dalam E2)
E24. ApplicationComponent "Tuya developer IOT" (di dalam E2)

Hubungan:
R1. Realization dari E1 ke E2
R2. Association dari E14 ke E16
R3. Association dari E20 ke E6
R4. Association dari E23 ke E18
R5. Association dari E24 ke E19
