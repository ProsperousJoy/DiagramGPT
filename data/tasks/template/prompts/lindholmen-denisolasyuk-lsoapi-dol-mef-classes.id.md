Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 81 elemen dan 30 hubungan.
Judul: MEF Classes

Elemen:
E1. Class "BandWidthProfileFlow"
E2. Operation "gettersForAllAttributes" (di dalam E1)
E3. Operation "settersForAllAttributes" (di dalam E1)
E4. Enumeration "EvcType"
E5. EnumerationLiteral "POINT_TO_POINT" (di dalam E4)
E6. EnumerationLiteral "MULTIPOINT_TO_MULTIPOINT" (di dalam E4)
E7. EnumerationLiteral "ROOTED_MULTIPOINT" (di dalam E4)
E8. Enumeration "FrameDelivery"
E9. EnumerationLiteral "DISCARD" (di dalam E8)
E10. EnumerationLiteral "UNCONDITIONAL" (di dalam E8)
E11. EnumerationLiteral "CONDITIONAL" (di dalam E8)
E12. Class "Evc" (di dalam E48)
E13. Operation "gettersForAllAttributes" (di dalam E12)
E14. Operation "settersForAllAttributes" (di dalam E12)
E15. Class "Uni"
E16. Enumeration "PhysicalLayer"
E17. EnumerationLiteral "100BASE_T" (di dalam E16)
E18. EnumerationLiteral "1000BASE_T" (di dalam E16)
E19. EnumerationLiteral "10GBASE_T" (di dalam E16)
E20. EnumerationLiteral "40GBASE_FR" (di dalam E16)
E21. Enumeration "UniResiliency"
E22. EnumerationLiteral "NONE" (di dalam E21)
E23. EnumerationLiteral "2_LINK" (di dalam E21)
E24. EnumerationLiteral "OTHER" (di dalam E21)
E25. Enumeration "FrameFormat"
E26. EnumerationLiteral "IEEE_802_3" (di dalam E25)
E27. Enumeration "BWProfilePerUni"
E28. EnumerationLiteral "NO" (di dalam E27)
E29. Enumeration "L2cpAddressSet"
E30. EnumerationLiteral "CTB" (di dalam E29)
E31. EnumerationLiteral "CTB_2" (di dalam E29)
E32. EnumerationLiteral "CTA" (di dalam E29)
E33. Class "EvcEndPoint"
E34. Enumeration "FrameColorIdType"
E35. EnumerationLiteral "NONE" (di dalam E34)
E36. EnumerationLiteral "EVC" (di dalam E34)
E37. EnumerationLiteral "CE_VLAN_COS" (di dalam E34)
E38. EnumerationLiteral "CE_VLAN_TAG_DEI" (di dalam E34)
E39. EnumerationLiteral "IP" (di dalam E34)
E40. Enumeration "Color"
E41. EnumerationLiteral "YELLOW" (di dalam E40)
E42. EnumerationLiteral "GREEN" (di dalam E40)
E43. Class "Ovc"
E44. Class "OvcEndPoint"
E45. Class "OvcUniEndEP"
E46. Class "OvcEnniEndEP"
E47. Class "evc Enni (ENNI Service Atributes)"
E48. Class "MEFSvc"
E49. Class "EvcPath"
E50. Class "OvcPath"
E51. Class "ELine"
E52. Class "ELAN"
E53. Class "ETree"
E54. Class "NWElement"
E55. Enumeration "UniRole"
E56. EnumerationLiteral "ROOT" (di dalam E55)
E57. EnumerationLiteral "LEAF" (di dalam E55)
E58. Class "CosPerformanceMetric"
E59. Class "OneWayFrameDelay"
E60. Class "OneWayInterFrameDelayVariation"
E61. Class "OneWayFrameLossRatio"
E62. Class "OneWayAvailability"
E63. Class "OneWayResiliency"
E64. Class "OneWayResiliency" (di dalam E63)
E65. Class "OneWayGroupAvailability"
E66. Class "OneWayResiliency" (di dalam E65)
E67. Class "SLSMgr"
E68. Class "CoSRepo" (di dalam E67)
E69. Class "CoSName"
E70. Class "BandwidthProfile"
E71. Enumeration "ColorMode"
E72. EnumerationLiteral "COLOR-AWARE" (di dalam E71)
E73. EnumerationLiteral "COLOR-BLIND" (di dalam E71)
E74. Class "DataFrameCoSIdMap"
E75. Enumeration "DataFrameCosId"
E76. EnumerationLiteral "EVC" (di dalam E75)
E77. EnumerationLiteral "CE_VLAN" (di dalam E75)
E78. EnumerationLiteral "IP" (di dalam E75)
E79. Class "IngressBWProflesCoSIdMap"
E80. Class "BWProfileRepo" (di dalam E67)
E81. Class "Host"

Hubungan:
R1. Generalization dari E46 ke E44
R2. Generalization dari E45 ke E44
R3. Association dari E45 ke E15
R4. Association dari E46 ke E47
R5. Association dari E33 ke E15
R6. Association dari E12 ke E49
R7. Association dari E49 ke E33
R8. Association dari E12 ke E43
R9. Association dari E43 ke E50
R10. Association dari E49 ke E50
R11. Association dari E50 ke E44
R12. Generalization dari E51 ke E48
R13. Generalization dari E52 ke E48
R14. Generalization dari E53 ke E48
R15. Association dari E15 ke E33
R16. Association dari E49 ke E54
R17. Association dari E50 ke E54
R18. Generalization dari E59 ke E58
R19. Generalization dari E60 ke E58
R20. Generalization dari E61 ke E58
R21. Generalization dari E62 ke E58
R22. Generalization dari E63 ke E58
R23. Generalization dari E65 ke E58
R24. Association dari E12 ke E69 "EVCPerformance"
R25. Association dari E69 ke E58 "performanceMetrics"
R26. Association dari E68 ke E69 "cosList"
R27. Association dari E70 ke E1 "BWProfileFlows"
R28. Association dari E33 ke E74 "dataFrameCoSIdMap"
R29. Association dari E80 ke E70 "BWProfileList"
R30. Association dari E33 ke E79 "IngressBWProfileCosIDMap"
