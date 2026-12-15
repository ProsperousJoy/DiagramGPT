Draw the following BPMN diagram in BPMN 2.0 XML. It has 19 elements and 17 relationships.
Title: 01-Vorbereitung-des-Warenversands-de

Elements:
E1. participant "Warenversand Hardware-Händler"
E2. lane "Leiter Logistik" (inside E1)
E3. task "Versicherung abschließen" (inside E2)
E4. lane "Sekretariat" (inside E1)
E5. task "Paketschein ausfüllen" (inside E4)
E6. inclusiveGateway (no label) (inside E4)
E7. inclusiveGateway (no label) (inside E4)
E8. task "Versandart klären" (inside E4)
E9. task "Angebote von 3 Spediteuren einholen" (inside E4)
E10. task "Spediteur beauftragen" (inside E4)
E11. parallelGateway (no label) (inside E4)
E12. exclusiveGateway "Sonderversand?" (inside E4)
E13. exclusiveGateway (no label) (inside E4)
E14. startEvent "Artikel zu versenden" (inside E4)
E15. lane "Lagerarbeiter" (inside E1)
E16. task "Ware verpacken" (inside E15)
E17. task "Ware bereitstellen" (inside E15)
E18. exclusiveGateway (no label) (inside E15)
E19. endEvent "Warenversand vorbereitet" (inside E15)

Relationships:
R1. sequenceFlow from E12 to E6 "nein"
R2. sequenceFlow from E6 to E3 "Versicherung erforderlich"
R3. sequenceFlow from E3 to E7
R4. sequenceFlow from E14 to E11
R5. sequenceFlow from E11 to E8
R6. sequenceFlow from E8 to E12
R7. sequenceFlow from E12 to E9 "ja"
R8. sequenceFlow from E9 to E10
R9. sequenceFlow from E10 to E13
R10. sequenceFlow from E7 to E13
R11. sequenceFlow from E13 to E18
R12. sequenceFlow from E16 to E18
R13. sequenceFlow from E18 to E17
R14. sequenceFlow from E17 to E19
R15. sequenceFlow from E11 to E16
R16. sequenceFlow from E5 to E7
R17. sequenceFlow from E6 to E5 "immer"
