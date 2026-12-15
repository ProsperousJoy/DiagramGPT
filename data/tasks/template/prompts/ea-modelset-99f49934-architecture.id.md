Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 15 hubungan.
Judul: Architecture

Elemen:
E1. ApplicationService "http endpoint"
E2. ApplicationComponent "http listner & routing"
E3. ApplicationComponent "GUI provider"
E4. Label "GUI should probably be separated from the production factory, because specific GUI concerns are addressed. This might include a specific GUI configuration!"
E5. DataObject "Context (part of request body)"
E6. DataObject "Reponse (any format)"
E7. Label "The product factory uses the context to find the corresponding configuration. This is used to fetch the triples by calling the appropriate client(s). If more than one client is addressed, the results is combined and possibly filtered. The result is a canonical LD serialization (currently: XML/RDF and XML/SPARQL-RESULT-SET). This is transformed to the relevant serialization"
E8. ApplicationComponent "Product factory"
E9. DataObject "Configuration"
E10. ApplicationComponent "Combine & Filter" (di dalam E8)
E11. ApplicationComponent "Transformation" (di dalam E8)
E12. DataObject "Canonical LD serialization"
E13. ApplicationInterface "Triples provider"
E14. ApplicationComponent "SPARQL client"
E15. ApplicationComponent "REST API client"
E16. ApplicationComponent "Structured content client"

Hubungan:
R1. Realization dari E2 ke E1
R2. Access dengan accessType=Write dari E2 ke E5
R3. Access dengan accessType=Read dari E2 ke E6
R4. Aggregation dari E14 ke E13
R5. Aggregation dari E15 ke E13
R6. Aggregation dari E16 ke E13
R7. Access dengan accessType=Read dari E8 ke E9
R8. Access dengan accessType=Read dari E8 ke E5
R9. Aggregation dari E10 ke E13
R10. Triggering dari E10 ke E13
R11. Access dengan accessType=Write dari E11 ke E6
R12. Access dengan accessType=Read dari E11 ke E12
R13. Serving dari E13 ke E8
R14. Access dengan accessType=Write dari E13 ke E12
R15. Line dari E7 ke E8
