Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 3 hubungan.
Judul: 2.2.2.4. Gamification - Conceptual Architecture Mapping

Elemen:
E1. BusinessFunction "4. Gamification"
E2. BusinessFunction "4.1. Score" (di dalam E1)
E3. BusinessFunction "4.2. Scoring rules" (di dalam E1)
E4. BusinessFunction "4.3. Redemption Rules" (di dalam E1)
E5. ApplicationComponent "HeyBlue Scoring"
E6. ApplicationComponent "HeyBlue Business Rules"
E7. Label "For the represented domain, this view describes how each reference business function is covered by a conceptual application"

Hubungan:
R1. Realization dari E5 ke E2
R2. Realization dari E6 ke E4
R3. Realization dari E6 ke E3
