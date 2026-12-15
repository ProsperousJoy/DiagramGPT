Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 4 relationships.
Title: 2.2.2.3. Ubiquity - Conceptual Architecture Mapping

Elements:
E1. BusinessFunction "3. Ubiquity"
E2. BusinessFunction "3.1. Location" (inside E1)
E3. BusinessFunction "3.2. Device" (inside E1)
E4. ApplicationComponent "HeyBlue Tracking & Notification"
E5. ApplicationComponent "HeyBlue User Service"
E6. ApplicationComponent "HeyBlue Mobile"
E7. ApplicationComponent "Device Registrator"
E8. Label "For the represented domain, this view describes how each reference business function is covered by a conceptual application"

Relationships:
R1. Realization from E7 to E3
R2. Realization from E4 to E2
R3. Realization from E5 to E3
R4. Realization from E6 to E2
