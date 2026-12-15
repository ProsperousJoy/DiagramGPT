Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 50 elemen dan 65 hubungan.
Judul: C.5.0

Elemen:
E1. userTask "Check if group of connected clients exists"
E2. participant "Bank"
E3. lane "Private Customer Account Manager" (di dalam E2)
E4. exclusiveGateway "Group of connected Clients existing?"
E5. exclusiveGateway (tanpa label)
E6. endEvent (tanpa label)
E7. startEvent "Check for connected clients"
E8. dataStoreReference "Customer Data (temporary storage)" (di dalam E2)
E9. dataStoreReference "Customer Data (temporary storage)" (di dalam E2)
E10. userTask "Document group of connected clients according to Capital Requirements Regulation (CRR)"
E11. userTask "Interview customer" (di dalam E3)
E12. userTask "Prove/Provide identity" (di dalam E3)
E13. userTask "Obtain supporting data and documents of the customer" (di dalam E3)
E14. userTask "Check customer documents" (di dalam E3)
E15. userTask "Copy, sign, and scan documents" (di dalam E3)
E16. userTask "File documents in customer file" (di dalam E3)
E17. userTask "Add personal data" (di dalam E3)
E18. userTask "Perform risk assessment of the customer" (di dalam E3)
E19. userTask "Document risk assessment" (di dalam E3)
E20. callActivity "Check for connected clients" (di dalam E3)
E21. userTask "Create customer in the system" (di dalam E3)
E22. exclusiveGateway (tanpa label) (di dalam E3)
E23. exclusiveGateway (tanpa label) (di dalam E3)
E24. exclusiveGateway "Legal entity or individual?" (di dalam E3)
E25. exclusiveGateway (tanpa label) (di dalam E3)
E26. exclusiveGateway "Data complete?" (di dalam E3)
E27. parallelGateway (tanpa label) (di dalam E3)
E28. parallelGateway (tanpa label) (di dalam E3)
E29. exclusiveGateway "Subject to approval?" (di dalam E3)
E30. endEvent dengan signalEventDefinition "Identity determined and new customer created" (di dalam E3)
E31. startEvent "Customer interested in Bank offer" (di dalam E3)
E32. dataObjectReference "Customer data [for KYC analysis]" (di dalam E2)
E33. dataObjectReference "Customer data [with connected clients analysis]" (di dalam E2)
E34. dataObjectReference "ID document [for analysis]" (di dalam E2)
E35. dataObjectReference "ID document [scanned]" (di dalam E2)
E36. userTask "Complete data and documents" (di dalam E3)
E37. userTask "Perform know your customer (KYC) activities" (di dalam E3)
E38. dataObjectReference "ID document [analysed]" (di dalam E2)
E39. dataObjectReference "Customer data [for risk assessment]" (di dalam E2)
E40. dataStoreReference "Bank System" (di dalam E2)
E41. lane "Corporate Account Manager" (di dalam E2)
E42. userTask "End business relation" (di dalam E41)
E43. userTask "Document the identity of the economic owner" (di dalam E41)
E44. exclusiveGateway "Identity of the economic owner certifiable?" (di dalam E41)
E45. endEvent "Business relation ended" (di dalam E41)
E46. lane "Head of Market Service" (di dalam E2)
E47. userTask "Check risk and decide about approval" (di dalam E46)
E48. task "Reject customer request" (di dalam E46)
E49. exclusiveGateway "Approval?" (di dalam E46)
E50. endEvent dengan signalEventDefinition "No business relation created" (di dalam E46)

Hubungan:
R1. dataOutputAssociation dari E12 ke E34
R2. dataInputAssociation dari E34 ke E13
R3. dataInputAssociation dari E34 ke E14
R4. dataOutputAssociation dari E14 ke E38
R5. dataInputAssociation dari E38 ke E15
R6. dataOutputAssociation dari E15 ke E35
R7. dataInputAssociation dari E35 ke E16
R8. dataOutputAssociation dari E16 ke E8
R9. dataOutputAssociation dari E17 ke E32
R10. dataOutputAssociation dari E17 ke E8
R11. dataInputAssociation dari E39 ke E18
R12. dataOutputAssociation dari E18 ke E8
R13. dataInputAssociation dari E39 ke E19
R14. dataOutputAssociation dari E19 ke E8
R15. dataInputAssociation dari E39 ke E20
R16. dataOutputAssociation dari E20 ke E33
R17. dataInputAssociation dari E33 ke E21
R18. dataInputAssociation dari E9 ke E21
R19. dataOutputAssociation dari E21 ke E40
R20. dataOutputAssociation dari E36 ke E38
R21. dataInputAssociation dari E32 ke E37
R22. dataOutputAssociation dari E37 ke E39
R23. dataOutputAssociation dari E37 ke E8
R24. dataInputAssociation dari E34 ke E43
R25. dataInputAssociation dari E39 ke E47
R26. sequenceFlow dari E31 ke E11
R27. sequenceFlow dari E11 ke E12
R28. sequenceFlow dari E12 ke E24
R29. sequenceFlow dari E24 ke E25 "Individual Person"
R30. sequenceFlow dari E13 ke E14
R31. sequenceFlow dari E14 ke E26
R32. sequenceFlow dari E26 ke E22 "Yes"
R33. sequenceFlow dari E15 ke E16
R34. sequenceFlow dari E16 ke E27
R35. sequenceFlow dari E27 ke E17
R36. sequenceFlow dari E17 ke E28
R37. sequenceFlow dari E28 ke E18
R38. sequenceFlow dari E18 ke E29
R39. sequenceFlow dari E29 ke E23 "No"
R40. sequenceFlow dari E19 ke E20
R41. sequenceFlow dari E20 ke E21
R42. sequenceFlow dari E21 ke E30
R43. sequenceFlow dari E26 ke E36 "No"
R44. sequenceFlow dari E36 ke E22
R45. sequenceFlow dari E27 ke E37
R46. sequenceFlow dari E37 ke E28
R47. sequenceFlow dari E24 ke E43 "Legal Entity"
R48. sequenceFlow dari E43 ke E44
R49. sequenceFlow dari E44 ke E25 "Yes"
R50. sequenceFlow dari E44 ke E42 "No"
R51. sequenceFlow dari E42 ke E45
R52. sequenceFlow dari E29 ke E47 "Yes"
R53. sequenceFlow dari E47 ke E49
R54. sequenceFlow dari E49 ke E23 "Yes"
R55. sequenceFlow dari E49 ke E48 "No"
R56. sequenceFlow dari E48 ke E50
R57. sequenceFlow dari E25 ke E13
R58. sequenceFlow dari E22 ke E15
R59. sequenceFlow dari E23 ke E19
R60. sequenceFlow dari E7 ke E1
R61. sequenceFlow dari E1 ke E4
R62. sequenceFlow dari E4 ke E10 "Yes"
R63. sequenceFlow dari E10 ke E5
R64. sequenceFlow dari E5 ke E6
R65. sequenceFlow dari E4 ke E5 "No"
