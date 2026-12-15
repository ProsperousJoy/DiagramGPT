Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 40 elements and 68 relationships.
Title: Developer Flow

Elements:
E1. BusinessFunction "Create Software Module"
E2. BusinessFunction "Create Code From Template"
E3. BusinessFunction "Write Code"
E4. BusinessFunction "Compile & Link"
E5. BusinessFunction "Test Module"
E6. BusinessFunction "Debug Module"
E7. BusinessFunction "Document Module"
E8. BusinessFunction "Translate Language"
E9. ApplicationComponent "Paladin"
E10. ApplicationComponent "Code Editor"
E11. ApplicationComponent "Debugger"
E12. BusinessFunction "Build Release"
E13. BusinessFunction "Create Package"
E14. DataObject "hpkg"
E15. ApplicationComponent "Paladin Main App" (inside E9)
E16. ApplicationComponent "Paladin Template Manager" (inside E9)
E17. ApplicationComponent "Module Runner" (inside E9)
E18. ApplicationComponent "Editor File Window" (inside E10)
E19. ApplicationComponent "Team Debugger" (inside E11)
E20. BusinessFunction "Publish Release"
E21. BusinessFunction "Publish Package"
E22. ApplicationComponent "Paladin Shell" (inside E9)
E23. ApplicationComponent "Paladin Project Manager" (inside E9)
E24. ApplicationComponent "Code Language Library"
E25. ApplicationComponent "Target Module Runtime"
E26. DataObject "Module Binary"
E27. ApplicationComponent "Haiku Porter"
E28. ApplicationComponent "Terminal"
E29. ApplicationComponent "Paladin Source Control" (inside E9)
E30. ApplicationComponent "Paladin Build Manager" (inside E9)
E31. ApplicationComponent "Module Build Mechanism"
E32. ApplicationComponent "Extension Point"
E33. ApplicationComponent "Translation Utility"
E34. ApplicationComponent "External Source Control"
E35. ApplicationComponent "Build Script"
E36. ApplicationComponent "GCC"
E37. DataObject "Catkeys"
E38. ApplicationComponent "Catkeys Editor"
E39. ApplicationComponent "Polyglot Translation Website"
E40. ApplicationComponent "Make"

Relationships:
R1. Flow from E12 to E20
R2. Flow from E4 to E5
R3. Flow from E13 to E21
R4. Access with accessType=Write from E13 to E14
R5. Flow from E1 to E7
R6. Flow from E1 to E2
R7. Flow from E6 to E3
R8. Flow from E7 to E12
R9. Flow from E7 to E8
R10. Flow from E20 to E13
R11. Flow from E5 to E12
R12. Flow from E5 to E6
R13. Flow from E5 to E3
R14. Flow from E8 to E12
R15. Flow from E3 to E4
R16. Flow from E3 to E7
R17. Flow from E3 to E8
R18. Triggering from E9 to E10
R19. Realization from E9 to E1
R20. Association from E9 to E32
R21. Triggering from E23 to E29
R22. Triggering from E23 to E30
R23. Triggering from E23 to E18
R24. Triggering from E23 to E16
R25. Realization from E23 to E4
R26. Triggering from E23 to E17
R27. Triggering from E23 to E24
R28. Triggering from E15 to E23
R29. Realization from E15 to E1
R30. Triggering from E22 to E23
R31. Realization from E29 to E20
R32. Triggering from E29 to E34
R33. Realization from E30 to E12
R34. Triggering from E30 to E31
R35. Realization from E16 to E2
R36. Realization from E17 to E5
R37. Triggering from E17 to E25
R38. Realization from E18 to E3
R39. Triggering from E18 to E24
R40. Realization from E18 to E7
R41. Flow from E2 to E3
R42. Realization from E19 to E6
R43. Association from E25 to E19
R44. Access with accessType=Write from E25 to E26
R45. Realization from E27 to E13
R46. Triggering from E27 to E34
R47. Triggering from E27 to E31
R48. Access with accessType=Write from E27 to E26
R49. Realization from E34 to E21
R50. Specialization from E34 to E32
R51. Access with accessType=Write from E31 to E26
R52. Specialization from E31 to E32
R53. Triggering from E31 to E24
R54. Specialization from E36 to E31
R55. Specialization from E40 to E31
R56. Access with accessType=Write from E40 to E37
R57. Triggering from E40 to E36
R58. Specialization from E35 to E31
R59. Triggering from E35 to E40
R60. Triggering from E28 to E27
R61. Triggering from E28 to E34
R62. Specialization from E24 to E32
R63. Access with accessType=Write from E33 to E37
R64. Realization from E33 to E8
R65. Specialization from E38 to E33
R66. Access with accessType=Write from E38 to E37
R67. Specialization from E39 to E33
R68. Access with accessType=Write from E39 to E37
