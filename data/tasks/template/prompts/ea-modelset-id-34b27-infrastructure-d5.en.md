Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 44 elements and 25 relationships.
Title: Infrastructure D5

Elements:
E1. Grouping "eeyore"
E2. CommunicationNetwork "reinaart"
E3. Path "ethernet (rhincodon)" (inside E2)
E4. Container "Storage"
E5. Node "raspberry pi 4" (inside E2)
E6. Device "TV" (inside E2)
E7. Path "Wi-Fi (eeyore)" (inside E1)
E8. Node "lutra: mini server" (inside E4)
E9. Device "Printer" (inside E1)
E10. ApplicationComponent "Home Assistant" (inside E5)
E11. ApplicationComponent "WebOs" (inside E6)
E12. Node "martes: chromebook" (inside E4)
E13. ApplicationComponent "MySQL database" (inside E5)
E14. Node "telenet: modem/router" (inside E1)
E15. Node "Phillips WIZ connected bulb" (inside E1)
E16. Device "security camera" (inside E2)
E17. Node "Tuya smart switches" (inside E1)
E18. ApplicationComponent "Camera web server" (inside E16)
E19. Device "Desktop PC" (inside E2)
E20. Node "router (carcharadon)" (inside E2)
E21. Path "ethernet (telenet)"
E22. Grouping "aslan: DMZ vlan"
E23. Node "gonatus: switch" (inside E22)
E24. Path "Wi-Fi (rhincodon)" (inside E2)
E25. Device "gulo: laptop" (inside E2)
E26. Node "chromecast" (inside E2)
E27. Device "aquila: phone" (inside E2)
E28. Path "ethernet (gonatus)" (inside E22)
E29. Node "nest mini" (inside E2)
E30. Device "milvago: phone" (inside E2)
E31. Node "entertainment system" (inside E22)
E32. Node "main server" (inside E22)
E33. Node "back-up server" (inside E22)
E34. Node "file server" (inside E22)
E35. ApplicationComponent "VLC" (inside E31)
E36. Device "ROM USB" (inside E22)
E37. ApplicationComponent "Museum" (inside E32)
E38. ApplicationComponent "sftp server" (inside E34)
E39. SystemSoftware "DVD Player" (inside E31)
E40. Device "external storage" (inside E22)
E41. ApplicationComponent "Squid Proxy" (inside E32)
E42. ApplicationComponent "arctos pay-attention" (inside E34)
E43. ApplicationComponent "Glances server" (inside E34)
E44. ApplicationComponent "Intrusion detection system (IDS)" (inside E32)

Relationships:
R1. Triggering from E33 to E28 "192.168.0.25"
R2. Triggering from E34 to E28 "192.168.0.27"
R3. Triggering from E32 to E28 "192.168.0.24"
R4. Triggering from E31 to E28 "192.168.0.26"
R5. Association from E36 to E31
R6. Triggering from E23 to E21 "192.168.0.23"
R7. Association from E40 to E34
R8. Triggering from E28 to E23 "192.168.0.23"
R9. Association from E14 to E7 "192.168.0.28"
R10. Triggering from E15 to E7
R11. Triggering from E9 to E7 "192.168.0.28"
R12. Triggering from E17 to E7
R13. Triggering from E21 to E14 "192.168.0.1"
R14. Triggering from E24 to E20 "192.168.2.1"
R15. Triggering from E27 to E24
R16. Triggering from E26 to E24
R17. Triggering from E3 to E20 "192.168.2.1"
R18. Triggering from E20 to E21 "192.168.0.21"
R19. Triggering from E16 to E3 "192.168.2.23"
R20. Triggering from E29 to E24
R21. Triggering from E19 to E3 "192.168.2.21"
R22. Triggering from E30 to E24
R23. Triggering from E6 to E3 "192.168.2.22"
R24. Triggering from E25 to E24
R25. Triggering from E5 to E3 "192.168.2.20"
