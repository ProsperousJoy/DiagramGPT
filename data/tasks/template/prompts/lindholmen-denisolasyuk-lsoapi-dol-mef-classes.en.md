Draw the following UML diagram in UML XMI. It has 81 elements and 30 relationships.
Title: MEF Classes

Elements:
E1. Class "BandWidthProfileFlow"
E2. Operation "gettersForAllAttributes" (inside E1)
E3. Operation "settersForAllAttributes" (inside E1)
E4. Enumeration "EvcType"
E5. EnumerationLiteral "POINT_TO_POINT" (inside E4)
E6. EnumerationLiteral "MULTIPOINT_TO_MULTIPOINT" (inside E4)
E7. EnumerationLiteral "ROOTED_MULTIPOINT" (inside E4)
E8. Enumeration "FrameDelivery"
E9. EnumerationLiteral "DISCARD" (inside E8)
E10. EnumerationLiteral "UNCONDITIONAL" (inside E8)
E11. EnumerationLiteral "CONDITIONAL" (inside E8)
E12. Class "Evc" (inside E48)
E13. Operation "gettersForAllAttributes" (inside E12)
E14. Operation "settersForAllAttributes" (inside E12)
E15. Class "Uni"
E16. Enumeration "PhysicalLayer"
E17. EnumerationLiteral "100BASE_T" (inside E16)
E18. EnumerationLiteral "1000BASE_T" (inside E16)
E19. EnumerationLiteral "10GBASE_T" (inside E16)
E20. EnumerationLiteral "40GBASE_FR" (inside E16)
E21. Enumeration "UniResiliency"
E22. EnumerationLiteral "NONE" (inside E21)
E23. EnumerationLiteral "2_LINK" (inside E21)
E24. EnumerationLiteral "OTHER" (inside E21)
E25. Enumeration "FrameFormat"
E26. EnumerationLiteral "IEEE_802_3" (inside E25)
E27. Enumeration "BWProfilePerUni"
E28. EnumerationLiteral "NO" (inside E27)
E29. Enumeration "L2cpAddressSet"
E30. EnumerationLiteral "CTB" (inside E29)
E31. EnumerationLiteral "CTB_2" (inside E29)
E32. EnumerationLiteral "CTA" (inside E29)
E33. Class "EvcEndPoint"
E34. Enumeration "FrameColorIdType"
E35. EnumerationLiteral "NONE" (inside E34)
E36. EnumerationLiteral "EVC" (inside E34)
E37. EnumerationLiteral "CE_VLAN_COS" (inside E34)
E38. EnumerationLiteral "CE_VLAN_TAG_DEI" (inside E34)
E39. EnumerationLiteral "IP" (inside E34)
E40. Enumeration "Color"
E41. EnumerationLiteral "YELLOW" (inside E40)
E42. EnumerationLiteral "GREEN" (inside E40)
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
E56. EnumerationLiteral "ROOT" (inside E55)
E57. EnumerationLiteral "LEAF" (inside E55)
E58. Class "CosPerformanceMetric"
E59. Class "OneWayFrameDelay"
E60. Class "OneWayInterFrameDelayVariation"
E61. Class "OneWayFrameLossRatio"
E62. Class "OneWayAvailability"
E63. Class "OneWayResiliency"
E64. Class "OneWayResiliency" (inside E63)
E65. Class "OneWayGroupAvailability"
E66. Class "OneWayResiliency" (inside E65)
E67. Class "SLSMgr"
E68. Class "CoSRepo" (inside E67)
E69. Class "CoSName"
E70. Class "BandwidthProfile"
E71. Enumeration "ColorMode"
E72. EnumerationLiteral "COLOR-AWARE" (inside E71)
E73. EnumerationLiteral "COLOR-BLIND" (inside E71)
E74. Class "DataFrameCoSIdMap"
E75. Enumeration "DataFrameCosId"
E76. EnumerationLiteral "EVC" (inside E75)
E77. EnumerationLiteral "CE_VLAN" (inside E75)
E78. EnumerationLiteral "IP" (inside E75)
E79. Class "IngressBWProflesCoSIdMap"
E80. Class "BWProfileRepo" (inside E67)
E81. Class "Host"

Relationships:
R1. Generalization from E46 to E44
R2. Generalization from E45 to E44
R3. Association from E45 to E15
R4. Association from E46 to E47
R5. Association from E33 to E15
R6. Association from E12 to E49
R7. Association from E49 to E33
R8. Association from E12 to E43
R9. Association from E43 to E50
R10. Association from E49 to E50
R11. Association from E50 to E44
R12. Generalization from E51 to E48
R13. Generalization from E52 to E48
R14. Generalization from E53 to E48
R15. Association from E15 to E33
R16. Association from E49 to E54
R17. Association from E50 to E54
R18. Generalization from E59 to E58
R19. Generalization from E60 to E58
R20. Generalization from E61 to E58
R21. Generalization from E62 to E58
R22. Generalization from E63 to E58
R23. Generalization from E65 to E58
R24. Association from E12 to E69 "EVCPerformance"
R25. Association from E69 to E58 "performanceMetrics"
R26. Association from E68 to E69 "cosList"
R27. Association from E70 to E1 "BWProfileFlows"
R28. Association from E33 to E74 "dataFrameCoSIdMap"
R29. Association from E80 to E70 "BWProfileList"
R30. Association from E33 to E79 "IngressBWProfileCosIDMap"
