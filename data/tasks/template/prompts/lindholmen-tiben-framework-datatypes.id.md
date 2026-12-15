Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 39 elemen dan 10 hubungan.
Judul: DataTypes

Elemen:
E1. Class "AssociativeArray"
E2. Operation "set" (di dalam E1)
E3. Operation "remove" (di dalam E1)
E4. Operation "get" (di dalam E1)
E5. Operation "has" (di dalam E1)
E6. Operation "find" (di dalam E1)
E7. Operation "createFromNativeArray" (di dalam E1)
E8. Operation "toNativeArray" (di dalam E1)
E9. Operation "isEmpty" (di dalam E1)
E10. Operation "merge" (di dalam E1)
E11. Class "AssociativeArrayFindResult"
E12. Interface "Collection"
E13. Operation "add" (di dalam E12)
E14. Operation "clear" (di dalam E12)
E15. Operation "isEmpty" (di dalam E12)
E16. Operation "remove" (di dalam E12)
E17. Operation "hasKey" (di dalam E12)
E18. Operation "get" (di dalam E12)
E19. Operation "set" (di dalam E12)
E20. Operation "setAsReadOnly" (di dalam E12)
E21. Operation "isReadOnly" (di dalam E12)
E22. Interface "ProxyCollection"
E23. Operation "defineAsProxyOf" (di dalam E22)
E24. Operation "defineAsSource" (di dalam E22)
E25. Operation "actAsAProxy" (di dalam E22)
E26. Interface "Converter"
E27. Operation "convert" (di dalam E26)
E28. Operation "reverse" (di dalam E26)
E29. Class "ProxyAbleGenericCollection"
E30. Interface "Iterator"
E31. Operation "rewind" (di dalam E30)
E32. Operation "current" (di dalam E30)
E33. Operation "valid" (di dalam E30)
E34. Operation "next" (di dalam E30)
E35. Operation "key" (di dalam E30)
E36. Interface "Countable"
E37. Operation "count" (di dalam E36)
E38. Class "GenericCollection"
E39. Operation "createFromNativeArray" (di dalam E38)

Hubungan:
R1. Dependency dari E1 ke E11 "generate"
R2. InterfaceRealization dari E29 ke E22 "InterfaceRealization1"
R3. Association dari E29 ke E12 "proxyAbleGenericCollection_collection_1"
R4. Association dari E29 ke E26 "proxyAbleGenericCollection_converter_1"
R5. Generalization dari E12 ke E30
R6. Generalization dari E12 ke E36
R7. Generalization dari E29 ke E38
R8. InterfaceRealization dari E38 ke E12 "InterfaceRealization1"
R9. InterfaceRealization dari E1 ke E36 "InterfaceRealization1"
R10. InterfaceRealization dari E1 ke E30 "InterfaceRealization2"
