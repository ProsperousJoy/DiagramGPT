Draw the following UML diagram in UML XMI. It has 29 elements and 9 relationships.
Title: Router

Elements:
E1. Class "HttpRequest"
E2. Operation "createFromClientRequest" (inside E1)
E3. Class "Route"
E4. Operation "hasVariables" (inside E3)
E5. Class "Router"
E6. Operation "handleCurrentHttpRequest" (inside E5)
E7. Operation "addRouteRule" (inside E5)
E8. Operation "followRoute" (inside E5)
E9. Operation "generateUri" (inside E5)
E10. Operation "getRouteRuleByName" (inside E5)
E11. Operation "forwardToRoute" (inside E5)
E12. Operation "redirectToRoute" (inside E5)
E13. Operation "Router" (inside E5)
E14. Class "RouteRule"
E15. Operation "matchHttpRequest" (inside E14)
E16. Operation "getRoute" (inside E14)
E17. Operation "create" (inside E14)
E18. Class "HttpResponse"
E19. Operation "sendToClient" (inside E18)
E20. Operation "createRedirectResponse" (inside E18)
E21. Operation "createDownloadFileResponse" (inside E18)
E22. Class "RouteUriManager"
E23. Operation "generateUri" (inside E22)
E24. Operation "matchAndParseUri" (inside E22)
E25. Class "RouteUriMatchAndParseResult"
E26. Class "Controller"
E27. Class "RouterPackageInitializer"
E28. Operation "RouterPackageInitializer" (inside E27)
E29. Interface "PackageInitializer"

Relationships:
R1. Dependency from E22 to E25 "stock results in"
R2. Dependency from E5 to E1 "generate from client request"
R3. Dependency from E14 to E3 "generate Route"
R4. Dependency from E14 to E22 "match uri"
R5. Dependency from E5 to E26 "executeAction"
R6. Dependency from E26 to E18 "create"
R7. Dependency from E5 to E18 "create Redirect response type"
R8. InterfaceRealization from E27 to E29 "InterfaceRealization1"
R9. Association from E5 to E14 "router_routeRule_1"
