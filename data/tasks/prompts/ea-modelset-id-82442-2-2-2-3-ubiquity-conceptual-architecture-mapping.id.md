Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 4 hubungan.
Judul: 2.2.2.3. Ubiquity - Conceptual Architecture Mapping

Elemen:
E1. BusinessFunction "3. Ubiquity"
E2. BusinessFunction "3.1. Location" (di dalam E1)
E3. BusinessFunction "3.2. Device" (di dalam E1)
E4. ApplicationComponent "HeyBlue Tracking & Notification"
E5. ApplicationComponent "HeyBlue User Service"
E6. ApplicationComponent "HeyBlue Mobile"
E7. ApplicationComponent "Device Registrator"
E8. Label "For the represented domain, this view describes how each reference business function is covered by a conceptual application"

Hubungan:
R1. Realization dari E7 ke E3
R2. Realization dari E4 ke E2
R3. Realization dari E5 ke E3
R4. Realization dari E6 ke E2
