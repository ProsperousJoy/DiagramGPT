Draw the following BPMN diagram in BPMN 2.0 XML. It has 50 elements and 65 relationships.
Title: C.5.0

Elements:
E1. userTask "Check if group of connected clients exists"
E2. participant "Bank"
E3. lane "Private Customer Account Manager" (inside E2)
E4. exclusiveGateway "Group of connected Clients existing?"
E5. exclusiveGateway (no label)
E6. endEvent (no label)
E7. startEvent "Check for connected clients"
E8. dataStoreReference "Customer Data (temporary storage)" (inside E2)
E9. dataStoreReference "Customer Data (temporary storage)" (inside E2)
E10. userTask "Document group of connected clients according to Capital Requirements Regulation (CRR)"
E11. userTask "Interview customer" (inside E3)
E12. userTask "Prove/Provide identity" (inside E3)
E13. userTask "Obtain supporting data and documents of the customer" (inside E3)
E14. userTask "Check customer documents" (inside E3)
E15. userTask "Copy, sign, and scan documents" (inside E3)
E16. userTask "File documents in customer file" (inside E3)
E17. userTask "Add personal data" (inside E3)
E18. userTask "Perform risk assessment of the customer" (inside E3)
E19. userTask "Document risk assessment" (inside E3)
E20. callActivity "Check for connected clients" (inside E3)
E21. userTask "Create customer in the system" (inside E3)
E22. exclusiveGateway (no label) (inside E3)
E23. exclusiveGateway (no label) (inside E3)
E24. exclusiveGateway "Legal entity or individual?" (inside E3)
E25. exclusiveGateway (no label) (inside E3)
E26. exclusiveGateway "Data complete?" (inside E3)
E27. parallelGateway (no label) (inside E3)
E28. parallelGateway (no label) (inside E3)
E29. exclusiveGateway "Subject to approval?" (inside E3)
E30. endEvent with signalEventDefinition "Identity determined and new customer created" (inside E3)
E31. startEvent "Customer interested in Bank offer" (inside E3)
E32. dataObjectReference "Customer data [for KYC analysis]" (inside E2)
E33. dataObjectReference "Customer data [with connected clients analysis]" (inside E2)
E34. dataObjectReference "ID document [for analysis]" (inside E2)
E35. dataObjectReference "ID document [scanned]" (inside E2)
E36. userTask "Complete data and documents" (inside E3)
E37. userTask "Perform know your customer (KYC) activities" (inside E3)
E38. dataObjectReference "ID document [analysed]" (inside E2)
E39. dataObjectReference "Customer data [for risk assessment]" (inside E2)
E40. dataStoreReference "Bank System" (inside E2)
E41. lane "Corporate Account Manager" (inside E2)
E42. userTask "End business relation" (inside E41)
E43. userTask "Document the identity of the economic owner" (inside E41)
E44. exclusiveGateway "Identity of the economic owner certifiable?" (inside E41)
E45. endEvent "Business relation ended" (inside E41)
E46. lane "Head of Market Service" (inside E2)
E47. userTask "Check risk and decide about approval" (inside E46)
E48. task "Reject customer request" (inside E46)
E49. exclusiveGateway "Approval?" (inside E46)
E50. endEvent with signalEventDefinition "No business relation created" (inside E46)

Relationships:
R1. dataOutputAssociation from E12 to E34
R2. dataInputAssociation from E34 to E13
R3. dataInputAssociation from E34 to E14
R4. dataOutputAssociation from E14 to E38
R5. dataInputAssociation from E38 to E15
R6. dataOutputAssociation from E15 to E35
R7. dataInputAssociation from E35 to E16
R8. dataOutputAssociation from E16 to E8
R9. dataOutputAssociation from E17 to E32
R10. dataOutputAssociation from E17 to E8
R11. dataInputAssociation from E39 to E18
R12. dataOutputAssociation from E18 to E8
R13. dataInputAssociation from E39 to E19
R14. dataOutputAssociation from E19 to E8
R15. dataInputAssociation from E39 to E20
R16. dataOutputAssociation from E20 to E33
R17. dataInputAssociation from E33 to E21
R18. dataInputAssociation from E9 to E21
R19. dataOutputAssociation from E21 to E40
R20. dataOutputAssociation from E36 to E38
R21. dataInputAssociation from E32 to E37
R22. dataOutputAssociation from E37 to E39
R23. dataOutputAssociation from E37 to E8
R24. dataInputAssociation from E34 to E43
R25. dataInputAssociation from E39 to E47
R26. sequenceFlow from E31 to E11
R27. sequenceFlow from E11 to E12
R28. sequenceFlow from E12 to E24
R29. sequenceFlow from E24 to E25 "Individual Person"
R30. sequenceFlow from E13 to E14
R31. sequenceFlow from E14 to E26
R32. sequenceFlow from E26 to E22 "Yes"
R33. sequenceFlow from E15 to E16
R34. sequenceFlow from E16 to E27
R35. sequenceFlow from E27 to E17
R36. sequenceFlow from E17 to E28
R37. sequenceFlow from E28 to E18
R38. sequenceFlow from E18 to E29
R39. sequenceFlow from E29 to E23 "No"
R40. sequenceFlow from E19 to E20
R41. sequenceFlow from E20 to E21
R42. sequenceFlow from E21 to E30
R43. sequenceFlow from E26 to E36 "No"
R44. sequenceFlow from E36 to E22
R45. sequenceFlow from E27 to E37
R46. sequenceFlow from E37 to E28
R47. sequenceFlow from E24 to E43 "Legal Entity"
R48. sequenceFlow from E43 to E44
R49. sequenceFlow from E44 to E25 "Yes"
R50. sequenceFlow from E44 to E42 "No"
R51. sequenceFlow from E42 to E45
R52. sequenceFlow from E29 to E47 "Yes"
R53. sequenceFlow from E47 to E49
R54. sequenceFlow from E49 to E23 "Yes"
R55. sequenceFlow from E49 to E48 "No"
R56. sequenceFlow from E48 to E50
R57. sequenceFlow from E25 to E13
R58. sequenceFlow from E22 to E15
R59. sequenceFlow from E23 to E19
R60. sequenceFlow from E7 to E1
R61. sequenceFlow from E1 to E4
R62. sequenceFlow from E4 to E10 "Yes"
R63. sequenceFlow from E10 to E5
R64. sequenceFlow from E5 to E6
R65. sequenceFlow from E4 to E5 "No"
