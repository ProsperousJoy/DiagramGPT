Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 40 elemen dan 68 hubungan.
Judul: Developer Flow

Elemen:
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
E15. ApplicationComponent "Paladin Main App" (di dalam E9)
E16. ApplicationComponent "Paladin Template Manager" (di dalam E9)
E17. ApplicationComponent "Module Runner" (di dalam E9)
E18. ApplicationComponent "Editor File Window" (di dalam E10)
E19. ApplicationComponent "Team Debugger" (di dalam E11)
E20. BusinessFunction "Publish Release"
E21. BusinessFunction "Publish Package"
E22. ApplicationComponent "Paladin Shell" (di dalam E9)
E23. ApplicationComponent "Paladin Project Manager" (di dalam E9)
E24. ApplicationComponent "Code Language Library"
E25. ApplicationComponent "Target Module Runtime"
E26. DataObject "Module Binary"
E27. ApplicationComponent "Haiku Porter"
E28. ApplicationComponent "Terminal"
E29. ApplicationComponent "Paladin Source Control" (di dalam E9)
E30. ApplicationComponent "Paladin Build Manager" (di dalam E9)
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

Hubungan:
R1. Flow dari E12 ke E20
R2. Flow dari E4 ke E5
R3. Flow dari E13 ke E21
R4. Access dengan accessType=Write dari E13 ke E14
R5. Flow dari E1 ke E7
R6. Flow dari E1 ke E2
R7. Flow dari E6 ke E3
R8. Flow dari E7 ke E12
R9. Flow dari E7 ke E8
R10. Flow dari E20 ke E13
R11. Flow dari E5 ke E12
R12. Flow dari E5 ke E6
R13. Flow dari E5 ke E3
R14. Flow dari E8 ke E12
R15. Flow dari E3 ke E4
R16. Flow dari E3 ke E7
R17. Flow dari E3 ke E8
R18. Triggering dari E9 ke E10
R19. Realization dari E9 ke E1
R20. Association dari E9 ke E32
R21. Triggering dari E23 ke E29
R22. Triggering dari E23 ke E30
R23. Triggering dari E23 ke E18
R24. Triggering dari E23 ke E16
R25. Realization dari E23 ke E4
R26. Triggering dari E23 ke E17
R27. Triggering dari E23 ke E24
R28. Triggering dari E15 ke E23
R29. Realization dari E15 ke E1
R30. Triggering dari E22 ke E23
R31. Realization dari E29 ke E20
R32. Triggering dari E29 ke E34
R33. Realization dari E30 ke E12
R34. Triggering dari E30 ke E31
R35. Realization dari E16 ke E2
R36. Realization dari E17 ke E5
R37. Triggering dari E17 ke E25
R38. Realization dari E18 ke E3
R39. Triggering dari E18 ke E24
R40. Realization dari E18 ke E7
R41. Flow dari E2 ke E3
R42. Realization dari E19 ke E6
R43. Association dari E25 ke E19
R44. Access dengan accessType=Write dari E25 ke E26
R45. Realization dari E27 ke E13
R46. Triggering dari E27 ke E34
R47. Triggering dari E27 ke E31
R48. Access dengan accessType=Write dari E27 ke E26
R49. Realization dari E34 ke E21
R50. Specialization dari E34 ke E32
R51. Access dengan accessType=Write dari E31 ke E26
R52. Specialization dari E31 ke E32
R53. Triggering dari E31 ke E24
R54. Specialization dari E36 ke E31
R55. Specialization dari E40 ke E31
R56. Access dengan accessType=Write dari E40 ke E37
R57. Triggering dari E40 ke E36
R58. Specialization dari E35 ke E31
R59. Triggering dari E35 ke E40
R60. Triggering dari E28 ke E27
R61. Triggering dari E28 ke E34
R62. Specialization dari E24 ke E32
R63. Access dengan accessType=Write dari E33 ke E37
R64. Realization dari E33 ke E8
R65. Specialization dari E38 ke E33
R66. Access dengan accessType=Write dari E38 ke E37
R67. Specialization dari E39 ke E33
R68. Access dengan accessType=Write dari E39 ke E37
