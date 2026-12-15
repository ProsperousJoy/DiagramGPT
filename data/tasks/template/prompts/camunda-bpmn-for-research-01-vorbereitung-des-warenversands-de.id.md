Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 19 elemen dan 17 hubungan.
Judul: 01-Vorbereitung-des-Warenversands-de

Elemen:
E1. participant "Warenversand Hardware-Händler"
E2. lane "Leiter Logistik" (di dalam E1)
E3. task "Versicherung abschließen" (di dalam E2)
E4. lane "Sekretariat" (di dalam E1)
E5. task "Paketschein ausfüllen" (di dalam E4)
E6. inclusiveGateway (tanpa label) (di dalam E4)
E7. inclusiveGateway (tanpa label) (di dalam E4)
E8. task "Versandart klären" (di dalam E4)
E9. task "Angebote von 3 Spediteuren einholen" (di dalam E4)
E10. task "Spediteur beauftragen" (di dalam E4)
E11. parallelGateway (tanpa label) (di dalam E4)
E12. exclusiveGateway "Sonderversand?" (di dalam E4)
E13. exclusiveGateway (tanpa label) (di dalam E4)
E14. startEvent "Artikel zu versenden" (di dalam E4)
E15. lane "Lagerarbeiter" (di dalam E1)
E16. task "Ware verpacken" (di dalam E15)
E17. task "Ware bereitstellen" (di dalam E15)
E18. exclusiveGateway (tanpa label) (di dalam E15)
E19. endEvent "Warenversand vorbereitet" (di dalam E15)

Hubungan:
R1. sequenceFlow dari E12 ke E6 "nein"
R2. sequenceFlow dari E6 ke E3 "Versicherung erforderlich"
R3. sequenceFlow dari E3 ke E7
R4. sequenceFlow dari E14 ke E11
R5. sequenceFlow dari E11 ke E8
R6. sequenceFlow dari E8 ke E12
R7. sequenceFlow dari E12 ke E9 "ja"
R8. sequenceFlow dari E9 ke E10
R9. sequenceFlow dari E10 ke E13
R10. sequenceFlow dari E7 ke E13
R11. sequenceFlow dari E13 ke E18
R12. sequenceFlow dari E16 ke E18
R13. sequenceFlow dari E18 ke E17
R14. sequenceFlow dari E17 ke E19
R15. sequenceFlow dari E11 ke E16
R16. sequenceFlow dari E5 ke E7
R17. sequenceFlow dari E6 ke E5 "immer"
