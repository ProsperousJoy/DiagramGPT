Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 12 hubungan.
Judul: SwitchOperator

Elemen:
E1. Requirement "Switch"
E2. TechnologyFunction "ISyncOperator"
E3. TechnologyFunction "SwitchOperator"
E4. TechnologyFunction "branch"
E5. TechnologyProcess "DoSync()"
E6. TechnologyProcess "Prepare()"
E7. TechnologyFunction "ISwitch switchLogic"
E8. Artifact "currentBranchName"
E9. TechnologyProcess "Switch()"

Hubungan:
R1. Realization dari E3 ke E1
R2. Aggregation dari E3 ke E4 "map[string]ISyncOperator"
R3. Specialization dari E3 ke E2
R4. Aggregation dari E3 ke E7
R5. Composition dari E3 ke E6
R6. Composition dari E3 ke E5
R7. Composition dari E7 ke E9
R8. Specialization dari E4 ke E2
R9. Serving dari E9 ke E6 "work -> Branch name"
R10. Access dengan accessType=Write dari E6 ke E8
R11. Triggering dari E5 ke E4
R12. Access dengan accessType=Read dari E5 ke E8
