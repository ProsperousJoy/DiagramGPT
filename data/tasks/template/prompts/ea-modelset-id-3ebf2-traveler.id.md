Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 24 hubungan.
Judul: Traveler

Elemen:
E1. Grouping "UseCase"
E2. Product "Purchasing Product" (di dalam E1)
E3. Stakeholder "Traveler" (di dalam E1)
E4. ApplicationProcess "Translate and Convert Image" (di dalam E1)
E5. BusinessActor "Traveler" (di dalam E1)
E6. Representation "Original product label at local language" (di dalam E1)
E7. ApplicationFunction "Capture Image" (di dalam E4)
E8. ApplicationInterface "ISeePricey.APP" (di dalam E1)
E9. ApplicationService "Product Label Translate and Convert" (di dalam E1)
E10. ApplicationFunction "Recognize Image" (di dalam E4)
E11. TechnologyService "Google OCR API" (di dalam E1)
E12. DataObject "Product Semantic Core" (di dalam E1)
E13. ApplicationFunction "Formalize Content" (di dalam E4)
E14. ApplicationInterface "ISeePricey GATE App" (di dalam E1)
E15. Representation "Product digital twin" (di dalam E1)
E16. ApplicationFunction "Translate Content" (di dalam E4)
E17. ApplicationFunction "Convert prices" (di dalam E4)
E18. DataObject "Formal Product Description" (di dalam E1)
E19. Value "Price conversion, Product label translation" (di dalam E1)
E20. AndJunction "Junction" (di dalam E4)
E21. Representation "Product label representation" (di dalam E1)
E22. ApplicationFunction "Prepare results representation" (di dalam E4)

Hubungan:
R1. Association dari E3 ke E2 "Wants to purchase"
R2. Association dari E6 ke E2
R3. Specialization dari E6 ke E15
R4. Serving dari E8 ke E5
R5. Triggering dari E8 ke E9
R6. Assignment dari E5 ke E3
R7. Realization dari E4 ke E9
R8. Access dengan accessType=Write dari E7 ke E6
R9. Triggering dari E7 ke E10
R10. Triggering dari E10 ke E13
R11. Access dengan accessType=Write dari E13 ke E12
R12. Access dengan accessType=Write dari E13 ke E15
R13. Triggering dari E13 ke E16
R14. Triggering dari E13 ke E17
R15. Triggering dari E16 ke E20
R16. Triggering dari E17 ke E20
R17. Access dengan accessType=Write dari E22 ke E21 "Converted and translated"
R18. Triggering dari E20 ke E22
R19. Aggregation dari E18 ke E12
R20. Association dari E18 ke E15
R21. Serving dari E11 ke E10
R22. Specialization dari E21 ke E15
R23. Association dari E19 ke R17
R24. Serving dari E14 ke E13
