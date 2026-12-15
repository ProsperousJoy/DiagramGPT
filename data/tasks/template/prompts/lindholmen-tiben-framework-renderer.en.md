Draw the following UML diagram in UML XMI. It has 10 elements and 4 relationships.
Title: Renderer

Elements:
E1. Class "TemplateRenderer"
E2. Operation "render" (inside E1)
E3. Operation "renderUsing" (inside E1)
E4. Class "SmartyEngine"
E5. Operation "SmartyEngine" (inside E4)
E6. Interface "TemplateEngine"
E7. Operation "render" (inside E6)
E8. Class "SmartyUriHandler"
E9. Operation "getUri" (inside E8)
E10. Class "Router"

Relationships:
R1. Dependency from E4 to E8 "register for use in templates"
R2. InterfaceRealization from E4 to E6 "InterfaceRealization1"
R3. Dependency from E8 to E10 "use for generating uris"
R4. Dependency from E1 to E6 "render templates using"
