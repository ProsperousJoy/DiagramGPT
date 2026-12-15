Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 4 hubungan.
Judul: Renderer

Elemen:
E1. Class "TemplateRenderer"
E2. Operation "render" (di dalam E1)
E3. Operation "renderUsing" (di dalam E1)
E4. Class "SmartyEngine"
E5. Operation "SmartyEngine" (di dalam E4)
E6. Interface "TemplateEngine"
E7. Operation "render" (di dalam E6)
E8. Class "SmartyUriHandler"
E9. Operation "getUri" (di dalam E8)
E10. Class "Router"

Hubungan:
R1. Dependency dari E4 ke E8 "register for use in templates"
R2. InterfaceRealization dari E4 ke E6 "InterfaceRealization1"
R3. Dependency dari E8 ke E10 "use for generating uris"
R4. Dependency dari E1 ke E6 "render templates using"
