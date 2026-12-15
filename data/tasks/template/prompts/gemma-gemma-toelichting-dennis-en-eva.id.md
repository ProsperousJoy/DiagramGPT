Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 6 hubungan.
Judul: Toelichting Dennis en Eva

Elemen:
E1. ApplicationComponent "Reïntegratie- en werkzoekendencomponent"
E2. Constraint "SuwiML berichtstandaard"
E3. Grouping "Sectorale dienstverlening"
E4. ApplicationComponent "Werkgeversinstrumentgids" (di dalam E3)
E5. ApplicationComponent "Werkzoekendeninstrumentgids" (di dalam E3)

Hubungan:
R1. Flow dari E1 ke E5
R2. Flow dari E1 ke E4
R3. Flow dari E4 ke E1
R4. Flow dari E5 ke E1
R5. Association dari E2 ke R3
R6. Association dari E2 ke R1
