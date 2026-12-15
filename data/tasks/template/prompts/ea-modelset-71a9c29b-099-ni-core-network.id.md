Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 51 elemen dan 64 hubungan.
Judul: 099_NI_Core network

Elemen:
E1. CommunicationNetwork "Core network"
E2. Node "CN1" (di dalam E1)
E3. TechnologyInterface "Quorum CN1 TCP/UDP 21000" (di dalam E2)
E4. SystemSoftware "Quorum CN1" (di dalam E2)
E5. SystemSoftware "Fluentd CN1" (di dalam E2)
E6. TechnologyInterface "Quorum CN1 22000" (di dalam E2)
E7. Path "Log quorum CN1" (di dalam E2)
E8. TechnologyInterface "Quorum CN1 RAFT 41000" (di dalam E2)
E9. SystemSoftware "Constellation CN1" (di dalam E2)
E10. TechnologyInterface "Constellation CN1 9000" (di dalam E2)
E11. Path "Log constellation CN1" (di dalam E2)
E12. Node "CN2" (di dalam E1)
E13. Node "CN5" (di dalam E1)
E14. TechnologyInterface "Quorum CN2 TCP/UDP 21000" (di dalam E12)
E15. TechnologyInterface "Quorum CN5 TCP/UDP 21000" (di dalam E13)
E16. SystemSoftware "Quorum CN2" (di dalam E12)
E17. SystemSoftware "Fluentd CN2" (di dalam E12)
E18. SystemSoftware "Quorum CN5" (di dalam E13)
E19. SystemSoftware "Fluentd CN5" (di dalam E13)
E20. TechnologyInterface "Quorum CN2 22000" (di dalam E12)
E21. Path "Log quorum CN2" (di dalam E12)
E22. Path "Log quorum CN5" (di dalam E13)
E23. TechnologyInterface "Quorum CN5 22000" (di dalam E13)
E24. TechnologyInterface "Quorum CN2 RAFT 41000" (di dalam E12)
E25. TechnologyInterface "Quorum CN5 RAFT 41000" (di dalam E13)
E26. SystemSoftware "Constellation CN5" (di dalam E13)
E27. SystemSoftware "Constellation CN2" (di dalam E12)
E28. TechnologyInterface "Constellation CN2 9000" (di dalam E12)
E29. Path "Log constellationCN2" (di dalam E12)
E30. Path "Log constellation CN5" (di dalam E13)
E31. TechnologyInterface "Constellation CN5 9000" (di dalam E13)
E32. Node "CN3" (di dalam E1)
E33. Node "CN4" (di dalam E1)
E34. TechnologyInterface "Quorum CN3 TCP/UDP 21000" (di dalam E32)
E35. TechnologyInterface "Quorum CN4 TCP/UDP 21000" (di dalam E33)
E36. SystemSoftware "Quorum CN3" (di dalam E32)
E37. SystemSoftware "Fluentd CN3" (di dalam E32)
E38. SystemSoftware "Fluentd CN4" (di dalam E33)
E39. SystemSoftware "Quorum CN4" (di dalam E33)
E40. TechnologyInterface "Quorum CN3 22000" (di dalam E32)
E41. Path "Log quorum CN3" (di dalam E32)
E42. Path "Log quorum CN4" (di dalam E33)
E43. TechnologyInterface "Quorum CN4 22000" (di dalam E33)
E44. TechnologyInterface "Quorum CN3 RAFT 41000" (di dalam E32)
E45. TechnologyInterface "Quorum CN4 RAFT 41000" (di dalam E33)
E46. SystemSoftware "Constellation CN3" (di dalam E32)
E47. SystemSoftware "Constellation CN4" (di dalam E33)
E48. TechnologyInterface "Constellation CN3 9000" (di dalam E32)
E49. Path "Log constellation CN3" (di dalam E32)
E50. Path "Log constellation CN4" (di dalam E33)
E51. TechnologyInterface "Constellation CN4 9000" (di dalam E33)

Hubungan:
R1. Triggering dari E4 ke E7
R2. Flow dari E4 ke E3
R3. Flow dari E4 ke E6
R4. Flow dari E4 ke E8
R5. Serving dari E9 ke E4
R6. Triggering dari E9 ke E11
R7. Flow dari E9 ke E10
R8. Triggering dari E5 ke E7
R9. Triggering dari E5 ke E11
R10. Flow dari E3 ke E14
R11. Flow dari E3 ke E34
R12. Flow dari E3 ke E35
R13. Flow dari E3 ke E15
R14. Flow dari E16 ke E14
R15. Triggering dari E16 ke E21
R16. Flow dari E16 ke E20
R17. Flow dari E16 ke E24
R18. Triggering dari E17 ke E21
R19. Triggering dari E17 ke E29
R20. Flow dari E14 ke E3
R21. Flow dari E14 ke E34
R22. Flow dari E14 ke E35
R23. Flow dari E14 ke E15
R24. Flow dari E27 ke E28
R25. Triggering dari E27 ke E29
R26. Serving dari E27 ke E16
R27. Triggering dari E36 ke E41
R28. Flow dari E36 ke E34
R29. Flow dari E36 ke E40
R30. Flow dari E36 ke E44
R31. Triggering dari E46 ke E49
R32. Serving dari E46 ke E36
R33. Flow dari E46 ke E48
R34. Triggering dari E37 ke E41
R35. Triggering dari E37 ke E49
R36. Flow dari E34 ke E3
R37. Flow dari E34 ke E14
R38. Flow dari E34 ke E35
R39. Flow dari E34 ke E15
R40. Triggering dari E39 ke E42
R41. Flow dari E39 ke E35
R42. Flow dari E39 ke E43
R43. Flow dari E39 ke E45
R44. Triggering dari E47 ke E50
R45. Serving dari E47 ke E39
R46. Flow dari E47 ke E51
R47. Triggering dari E38 ke E50
R48. Triggering dari E38 ke E42
R49. Flow dari E35 ke E34
R50. Flow dari E35 ke E14
R51. Flow dari E35 ke E3
R52. Flow dari E35 ke E15
R53. Flow dari E15 ke E3
R54. Flow dari E15 ke E14
R55. Flow dari E15 ke E34
R56. Flow dari E15 ke E35
R57. Flow dari E18 ke E15
R58. Triggering dari E18 ke E22
R59. Flow dari E18 ke E23
R60. Flow dari E18 ke E25
R61. Flow dari E26 ke E31
R62. Triggering dari E26 ke E30
R63. Triggering dari E19 ke E30
R64. Triggering dari E19 ke E22
