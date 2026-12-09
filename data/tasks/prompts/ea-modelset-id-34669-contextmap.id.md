Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 6 hubungan.
Judul: ContextMap

Elemen:
E1. Grouping "Telegram BC"
E2. Grouping "Identity BC"
E3. Grouping "Project Management BC"
E4. Grouping "Voting BC"
E5. Grouping "Grade BC"
E6. Container "LEGEND"
E7. Label (tanpa label) (di dalam E6)
E8. Label "Bounded Context" (di dalam E6)
E9. Label (tanpa label) (di dalam E6)
E10. Label (tanpa label) (di dalam E6)
E11. Label "In this Context Map, relations can be: - Conformist: 2 teams in an upstream/downstream relationship. Upstream has no motivation to provide specific or new features for the downstream team. Downstream team doesn't put effort in translation. - Customer/Supplier: 2 teams in an upstream/downstream relationship. Upstream can succeed interdependently of the downstream team. Downstream priorities factor into upstream planning." (di dalam E6)

Hubungan:
R1. Serving dari E2 ke E5 "Published Language"
R2. Serving dari E2 ke E4 "Published Language"
R3. Serving dari E2 ke E3 "Published Language"
R4. Serving dari E5 ke E4 "Conformist"
R5. Line dari E9 ke E10
R6. Assignment dari E1 ke E2 "Anti-Corruption Layer"
