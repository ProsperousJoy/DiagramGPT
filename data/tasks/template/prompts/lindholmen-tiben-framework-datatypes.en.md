Draw the following UML diagram in UML XMI. It has 39 elements and 10 relationships.
Title: DataTypes

Elements:
E1. Class "AssociativeArray"
E2. Operation "set" (inside E1)
E3. Operation "remove" (inside E1)
E4. Operation "get" (inside E1)
E5. Operation "has" (inside E1)
E6. Operation "find" (inside E1)
E7. Operation "createFromNativeArray" (inside E1)
E8. Operation "toNativeArray" (inside E1)
E9. Operation "isEmpty" (inside E1)
E10. Operation "merge" (inside E1)
E11. Class "AssociativeArrayFindResult"
E12. Interface "Collection"
E13. Operation "add" (inside E12)
E14. Operation "clear" (inside E12)
E15. Operation "isEmpty" (inside E12)
E16. Operation "remove" (inside E12)
E17. Operation "hasKey" (inside E12)
E18. Operation "get" (inside E12)
E19. Operation "set" (inside E12)
E20. Operation "setAsReadOnly" (inside E12)
E21. Operation "isReadOnly" (inside E12)
E22. Interface "ProxyCollection"
E23. Operation "defineAsProxyOf" (inside E22)
E24. Operation "defineAsSource" (inside E22)
E25. Operation "actAsAProxy" (inside E22)
E26. Interface "Converter"
E27. Operation "convert" (inside E26)
E28. Operation "reverse" (inside E26)
E29. Class "ProxyAbleGenericCollection"
E30. Interface "Iterator"
E31. Operation "rewind" (inside E30)
E32. Operation "current" (inside E30)
E33. Operation "valid" (inside E30)
E34. Operation "next" (inside E30)
E35. Operation "key" (inside E30)
E36. Interface "Countable"
E37. Operation "count" (inside E36)
E38. Class "GenericCollection"
E39. Operation "createFromNativeArray" (inside E38)

Relationships:
R1. Dependency from E1 to E11 "generate"
R2. InterfaceRealization from E29 to E22 "InterfaceRealization1"
R3. Association from E29 to E12 "proxyAbleGenericCollection_collection_1"
R4. Association from E29 to E26 "proxyAbleGenericCollection_converter_1"
R5. Generalization from E12 to E30
R6. Generalization from E12 to E36
R7. Generalization from E29 to E38
R8. InterfaceRealization from E38 to E12 "InterfaceRealization1"
R9. InterfaceRealization from E1 to E36 "InterfaceRealization1"
R10. InterfaceRealization from E1 to E30 "InterfaceRealization2"
