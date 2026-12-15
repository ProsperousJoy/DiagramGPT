Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 30 elemen dan 14 hubungan.
Judul: NewDiagram

Elemen:
E1. Class "Engine"
E2. Interface "IFeatureConfig"
E3. Operation "isConfigurable" (di dalam E2)
E4. Operation "configure" (di dalam E2)
E5. Operation "isConfigured" (di dalam E2)
E6. Class "LaurinFeature"
E7. Operation "doConfiguration" (di dalam E6)
E8. Interface "IEngine"
E9. Operation "run" (di dalam E8)
E10. Class "BackingSensor"
E11. Interface "IBackingSensorAPI"
E12. Operation "hasBackingSensor" (di dalam E11)
E13. Operation "isLaurinCar" (di dalam E11)
E14. Operation "enableBackingSensor" (di dalam E11)
E15. Class "BackingSensorUMLAPI"
E16. Package "UML"
E17. Class "Model" (di dalam E16)
E18. Class "ParkAissist"
E19. Interface "IParkAssistAPI"
E20. Operation "isLaurinCar" (di dalam E19)
E21. Operation "hasParkAssist" (di dalam E19)
E22. Operation "enableParkAssist" (di dalam E19)
E23. Operation "hasBackingSensort" (di dalam E19)
E24. Class "ParkAssitUMLAPI"
E25. Class "Utilities"
E26. Operation "createClass" (di dalam E25)
E27. Operation "createProperty" (di dalam E25)
E28. Operation "findClassIn" (di dalam E25)
E29. Operation "findBasePackage" (di dalam E25)
E30. Operation "findLaurinClass" (di dalam E25)

Hubungan:
R1. Association dari E1 ke E2
R2. InterfaceRealization dari E1 ke E8
R3. InterfaceRealization dari E6 ke E2
R4. Generalization dari E10 ke E6
R5. InterfaceRealization dari E15 ke E11
R6. Association dari E10 ke E11 "api"
R7. Generalization dari E18 ke E6
R8. Association dari E18 ke E19 "api"
R9. InterfaceRealization dari E24 ke E19
R10. Usage dari E15 ke E25 "calls"
R11. Usage dari E24 ke E25 "calls"
R12. Association dari E24 ke E17 "model"
R13. Association dari E15 ke E17 "model"
R14. Usage dari E25 ke E17 "modifies"
