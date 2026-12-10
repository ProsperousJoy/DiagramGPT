Draw the following UML diagram in UML XMI. It has 16 elements and 13 relationships.
Title: ClassDiagram_AbstractFactoryDesignPattern

Elements:
E1. Class "Client"
E2. Interface "AbstractFactory"
E3. Operation "createProductA" (inside E2)
E4. Operation "createProductB" (inside E2)
E5. Interface "ProductA"
E6. Interface "ProductB"
E7. Class "ConcreteFactoryX"
E8. Operation "createProductA" (inside E7)
E9. Operation "createProductB" (inside E7)
E10. Class "ConcreteFactoryY"
E11. Operation "createProductA" (inside E10)
E12. Operation "createProductB" (inside E10)
E13. Class "ProductAX"
E14. Class "ProductAY"
E15. Class "ProductBX"
E16. Class "ProductBY"

Relationships:
R1. InterfaceRealization from E16 to E6
R2. InterfaceRealization from E15 to E6
R3. InterfaceRealization from E14 to E5
R4. InterfaceRealization from E13 to E5
R5. InterfaceRealization from E10 to E2
R6. InterfaceRealization from E7 to E2
R7. Usage from E1 to E2
R8. Usage from E1 to E5
R9. Usage from E1 to E6
R10. Dependency from E7 to E13
R11. Dependency from E7 to E15
R12. Dependency from E10 to E14
R13. Dependency from E10 to E16
