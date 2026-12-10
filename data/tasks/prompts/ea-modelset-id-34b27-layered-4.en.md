Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 39 elements and 26 relationships.
Title: Layered

Elements:
E1. BusinessActor "Everyone"
E2. BusinessActor "MEEEEEE"
E3. BusinessActor "Not me"
E4. BusinessProcess "Portfolio Journey" (inside E1)
E5. BusinessService "IoT Dashboard"
E6. BusinessService "Static Webpage deployment: Zoo-web"
E7. BusinessService "Infrastructural support: Zoo-net"
E8. BusinessService "Knowledge base: MUSEUM"
E9. BusinessProcess "Access online knowledge base" (inside E8)
E10. BusinessService "Multimedia"
E11. BusinessProcess "Interaction journey" (inside E5)
E12. BusinessProcess "Automation journey" (inside E5)
E13. ApplicationComponent "VLC"
E14. ApplicationComponent "retropie"
E15. ApplicationService "Application Service" (inside E13)
E16. ApplicationService "Intrusion Detection"
E17. ApplicationComponent "Plex"
E18. ApplicationService "Documentation website"
E19. ApplicationService "Remote access"
E20. ApplicationService "Portfolio website"
E21. ApplicationComponent "G.I.N.G.E.R. docs" (inside E18)
E22. ApplicationComponent "docs" (inside E18)
E23. ApplicationComponent "Portfolio page" (inside E20)
E24. ApplicationService "Mobile App"
E25. ApplicationService "IoT Hub"
E26. ApplicationService "Voice Assistant"
E27. ApplicationService "Wiki"
E28. ApplicationService "Proxy"
E29. ApplicationComponent "Google Assistant" (inside E26)
E30. ApplicationService "Landing website"
E31. ApplicationComponent "Home Assistant"
E32. ApplicationComponent "Apache"
E33. ApplicationComponent "Dokuwiki"
E34. ApplicationComponent "Squid Proxy"
E35. ApplicationComponent "VPN"
E36. ApplicationComponent "Landing static page"
E37. ApplicationComponent "SSH"
E38. BusinessService "Old games"
E39. BusinessService "DVD playing"

Relationships:
R1. Assignment from E2 to E8
R2. Assignment from E2 to E5
R3. Assignment from E2 to E7
R4. Assignment from E2 to E10
R5. Serving from E6 to E4
R6. Serving from E27 to E8
R7. Serving from E30 to E6
R8. Serving from E20 to E6
R9. Serving from E24 to E5
R10. Serving from E18 to E6
R11. Association from E21 to E22
R12. Serving from E25 to E5
R13. Realization from E31 to E24
R14. Realization from E31 to E25
R15. Realization from E33 to E27
R16. Realization from E32 to E27
R17. Realization from E32 to E24
R18. Realization from E36 to E30
R19. Realization from E32 to E30
R20. Realization from E35 to E19
R21. Realization from E37 to E19
R22. Realization from E34 to E19
R23. Serving from E17 to E10
R24. Serving from E13 to E10
R25. Serving from E14 to E10
R26. Assignment from E3 to E7
