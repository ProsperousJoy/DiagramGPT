Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 13 relationships.
Title: Malibu Point Layered

Elements:
E1. BusinessActor "MEEEEEE"
E2. BusinessService "IoT Dashboard"
E3. BusinessService "Virtual Assistant"
E4. BusinessService "Home Automation"
E5. BusinessProcess "Interaction journey" (inside E2)
E6. BusinessProcess "Automation journey" (inside E2)
E7. ApplicationService "Mobile App"
E8. ApplicationService "Website"
E9. ApplicationService "IoT Hub"
E10. ApplicationService "Voice Assistant"
E11. ApplicationComponent "Google Assistant" (inside E10)
E12. ApplicationComponent "Home Assistant"
E13. ApplicationComponent "Apache"

Relationships:
R1. Assignment from E1 to E2
R2. Assignment from E1 to E4
R3. Assignment from E1 to E3
R4. Serving from E7 to E2
R5. Serving from E9 to E2
R6. Serving from E9 to E3
R7. Serving from E9 to E4
R8. Serving from E10 to E3
R9. Realization from E12 to E7
R10. Realization from E12 to E9
R11. Realization from E12 to E8
R12. Realization from E13 to E7
R13. Realization from E13 to E8
