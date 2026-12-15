Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 51 elements and 64 relationships.
Title: 099_NI_Core network

Elements:
E1. CommunicationNetwork "Core network"
E2. Node "CN1" (inside E1)
E3. TechnologyInterface "Quorum CN1 TCP/UDP 21000" (inside E2)
E4. SystemSoftware "Quorum CN1" (inside E2)
E5. SystemSoftware "Fluentd CN1" (inside E2)
E6. TechnologyInterface "Quorum CN1 22000" (inside E2)
E7. Path "Log quorum CN1" (inside E2)
E8. TechnologyInterface "Quorum CN1 RAFT 41000" (inside E2)
E9. SystemSoftware "Constellation CN1" (inside E2)
E10. TechnologyInterface "Constellation CN1 9000" (inside E2)
E11. Path "Log constellation CN1" (inside E2)
E12. Node "CN2" (inside E1)
E13. Node "CN5" (inside E1)
E14. TechnologyInterface "Quorum CN2 TCP/UDP 21000" (inside E12)
E15. TechnologyInterface "Quorum CN5 TCP/UDP 21000" (inside E13)
E16. SystemSoftware "Quorum CN2" (inside E12)
E17. SystemSoftware "Fluentd CN2" (inside E12)
E18. SystemSoftware "Quorum CN5" (inside E13)
E19. SystemSoftware "Fluentd CN5" (inside E13)
E20. TechnologyInterface "Quorum CN2 22000" (inside E12)
E21. Path "Log quorum CN2" (inside E12)
E22. Path "Log quorum CN5" (inside E13)
E23. TechnologyInterface "Quorum CN5 22000" (inside E13)
E24. TechnologyInterface "Quorum CN2 RAFT 41000" (inside E12)
E25. TechnologyInterface "Quorum CN5 RAFT 41000" (inside E13)
E26. SystemSoftware "Constellation CN5" (inside E13)
E27. SystemSoftware "Constellation CN2" (inside E12)
E28. TechnologyInterface "Constellation CN2 9000" (inside E12)
E29. Path "Log constellationCN2" (inside E12)
E30. Path "Log constellation CN5" (inside E13)
E31. TechnologyInterface "Constellation CN5 9000" (inside E13)
E32. Node "CN3" (inside E1)
E33. Node "CN4" (inside E1)
E34. TechnologyInterface "Quorum CN3 TCP/UDP 21000" (inside E32)
E35. TechnologyInterface "Quorum CN4 TCP/UDP 21000" (inside E33)
E36. SystemSoftware "Quorum CN3" (inside E32)
E37. SystemSoftware "Fluentd CN3" (inside E32)
E38. SystemSoftware "Fluentd CN4" (inside E33)
E39. SystemSoftware "Quorum CN4" (inside E33)
E40. TechnologyInterface "Quorum CN3 22000" (inside E32)
E41. Path "Log quorum CN3" (inside E32)
E42. Path "Log quorum CN4" (inside E33)
E43. TechnologyInterface "Quorum CN4 22000" (inside E33)
E44. TechnologyInterface "Quorum CN3 RAFT 41000" (inside E32)
E45. TechnologyInterface "Quorum CN4 RAFT 41000" (inside E33)
E46. SystemSoftware "Constellation CN3" (inside E32)
E47. SystemSoftware "Constellation CN4" (inside E33)
E48. TechnologyInterface "Constellation CN3 9000" (inside E32)
E49. Path "Log constellation CN3" (inside E32)
E50. Path "Log constellation CN4" (inside E33)
E51. TechnologyInterface "Constellation CN4 9000" (inside E33)

Relationships:
R1. Triggering from E4 to E7
R2. Flow from E4 to E3
R3. Flow from E4 to E6
R4. Flow from E4 to E8
R5. Serving from E9 to E4
R6. Triggering from E9 to E11
R7. Flow from E9 to E10
R8. Triggering from E5 to E7
R9. Triggering from E5 to E11
R10. Flow from E3 to E14
R11. Flow from E3 to E34
R12. Flow from E3 to E35
R13. Flow from E3 to E15
R14. Flow from E16 to E14
R15. Triggering from E16 to E21
R16. Flow from E16 to E20
R17. Flow from E16 to E24
R18. Triggering from E17 to E21
R19. Triggering from E17 to E29
R20. Flow from E14 to E3
R21. Flow from E14 to E34
R22. Flow from E14 to E35
R23. Flow from E14 to E15
R24. Flow from E27 to E28
R25. Triggering from E27 to E29
R26. Serving from E27 to E16
R27. Triggering from E36 to E41
R28. Flow from E36 to E34
R29. Flow from E36 to E40
R30. Flow from E36 to E44
R31. Triggering from E46 to E49
R32. Serving from E46 to E36
R33. Flow from E46 to E48
R34. Triggering from E37 to E41
R35. Triggering from E37 to E49
R36. Flow from E34 to E3
R37. Flow from E34 to E14
R38. Flow from E34 to E35
R39. Flow from E34 to E15
R40. Triggering from E39 to E42
R41. Flow from E39 to E35
R42. Flow from E39 to E43
R43. Flow from E39 to E45
R44. Triggering from E47 to E50
R45. Serving from E47 to E39
R46. Flow from E47 to E51
R47. Triggering from E38 to E50
R48. Triggering from E38 to E42
R49. Flow from E35 to E34
R50. Flow from E35 to E14
R51. Flow from E35 to E3
R52. Flow from E35 to E15
R53. Flow from E15 to E3
R54. Flow from E15 to E14
R55. Flow from E15 to E34
R56. Flow from E15 to E35
R57. Flow from E18 to E15
R58. Triggering from E18 to E22
R59. Flow from E18 to E23
R60. Flow from E18 to E25
R61. Flow from E26 to E31
R62. Triggering from E26 to E30
R63. Triggering from E19 to E30
R64. Triggering from E19 to E22
