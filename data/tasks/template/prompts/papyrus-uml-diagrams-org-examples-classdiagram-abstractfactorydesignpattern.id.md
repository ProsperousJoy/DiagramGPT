Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 16 elemen dan 13 hubungan.
Judul: ClassDiagram_AbstractFactoryDesignPattern

Elemen:
E1. Class "Client"
E2. Interface "AbstractFactory"
E3. Operation "createProductA" (di dalam E2)
E4. Operation "createProductB" (di dalam E2)
E5. Interface "ProductA"
E6. Interface "ProductB"
E7. Class "ConcreteFactoryX"
E8. Operation "createProductA" (di dalam E7)
E9. Operation "createProductB" (di dalam E7)
E10. Class "ConcreteFactoryY"
E11. Operation "createProductA" (di dalam E10)
E12. Operation "createProductB" (di dalam E10)
E13. Class "ProductAX"
E14. Class "ProductAY"
E15. Class "ProductBX"
E16. Class "ProductBY"

Hubungan:
R1. InterfaceRealization dari E16 ke E6
R2. InterfaceRealization dari E15 ke E6
R3. InterfaceRealization dari E14 ke E5
R4. InterfaceRealization dari E13 ke E5
R5. InterfaceRealization dari E10 ke E2
R6. InterfaceRealization dari E7 ke E2
R7. Usage dari E1 ke E2
R8. Usage dari E1 ke E5
R9. Usage dari E1 ke E6
R10. Dependency dari E7 ke E13
R11. Dependency dari E7 ke E15
R12. Dependency dari E10 ke E14
R13. Dependency dari E10 ke E16
