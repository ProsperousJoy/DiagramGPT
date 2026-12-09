Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 29 elemen dan 9 hubungan.
Judul: Router

Elemen:
E1. Class "HttpRequest"
E2. Operation "createFromClientRequest" (di dalam E1)
E3. Class "Route"
E4. Operation "hasVariables" (di dalam E3)
E5. Class "Router"
E6. Operation "handleCurrentHttpRequest" (di dalam E5)
E7. Operation "addRouteRule" (di dalam E5)
E8. Operation "followRoute" (di dalam E5)
E9. Operation "generateUri" (di dalam E5)
E10. Operation "getRouteRuleByName" (di dalam E5)
E11. Operation "forwardToRoute" (di dalam E5)
E12. Operation "redirectToRoute" (di dalam E5)
E13. Operation "Router" (di dalam E5)
E14. Class "RouteRule"
E15. Operation "matchHttpRequest" (di dalam E14)
E16. Operation "getRoute" (di dalam E14)
E17. Operation "create" (di dalam E14)
E18. Class "HttpResponse"
E19. Operation "sendToClient" (di dalam E18)
E20. Operation "createRedirectResponse" (di dalam E18)
E21. Operation "createDownloadFileResponse" (di dalam E18)
E22. Class "RouteUriManager"
E23. Operation "generateUri" (di dalam E22)
E24. Operation "matchAndParseUri" (di dalam E22)
E25. Class "RouteUriMatchAndParseResult"
E26. Class "Controller"
E27. Class "RouterPackageInitializer"
E28. Operation "RouterPackageInitializer" (di dalam E27)
E29. Interface "PackageInitializer"

Hubungan:
R1. Dependency dari E22 ke E25 "stock results in"
R2. Dependency dari E5 ke E1 "generate from client request"
R3. Dependency dari E14 ke E3 "generate Route"
R4. Dependency dari E14 ke E22 "match uri"
R5. Dependency dari E5 ke E26 "executeAction"
R6. Dependency dari E26 ke E18 "create"
R7. Dependency dari E5 ke E18 "create Redirect response type"
R8. InterfaceRealization dari E27 ke E29 "InterfaceRealization1"
R9. Association dari E5 ke E14 "router_routeRule_1"
