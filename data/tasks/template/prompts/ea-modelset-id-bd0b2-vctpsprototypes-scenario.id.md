Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 50 elemen dan 25 hubungan.
Judul: VCTPSPrototypes Scenario

Elemen:
E1. Representation "Request for Quotation (RFQ) >"
E2. Grouping "Suppliers"
E3. Label "Mary's Market Garden 1234 Mary Street, Mary ,MA 12345 (212) 123-1234"
E4. BusinessActor "Mary's Market Garden" (di dalam E2)
E5. BusinessActor "Mark Accounting" (di dalam E2)
E6. BusinessActor "Melanie Sales" (di dalam E2)
E7. BusinessActor "Mo Shipping" (di dalam E2)
E8. Representation "< Quotation (Quote)"
E9. Label "David's Cabbages 1234 David Road David, DE 23456 (302) 123-1234"
E10. BusinessActor "David's Cabbages" (di dalam E2)
E11. BusinessActor "Darla Accounting" (di dalam E2)
E12. BusinessActor "Dean Sales" (di dalam E2)
E13. BusinessActor "Donna Shipping" (di dalam E2)
E14. Label "Cabbages, USD$20.80 cwt Carrots, USD$28.90 cwt Cauliflower, USD$39.10 cwt"
E15. BusinessObject "Item Catalog"
E16. Representation "Purchase Order (Order) >"
E17. BusinessActor "Paul's Produce" (di dalam E2)
E18. BusinessActor "Pat Accounting" (di dalam E2)
E19. BusinessActor "Peter Sales" (di dalam E2)
E20. BusinessActor "Polly Shipping" (di dalam E2)
E21. Label "ABC Grocery 1234 ABC Street, ABC, AL 12345 (205) 123-1234"
E22. Label "Paul's Produce 1234 Paul Place Paul, PA 13579 (215) 123-1234"
E23. BusinessObject "Legal Entity Register"
E24. Grouping "Buyer"
E25. BusinessActor "ABC Grocery" (di dalam E24)
E26. BusinessObject "Financial Account Register"
E27. Representation "< Order Acceptance(Confirmation)"
E28. BusinessActor "Bob Buyer" (di dalam E24)
E29. Representation "Forwarding Instructions (Packing List) >"
E30. Representation "< Bill of Lading"
E31. Representation "< Waybill"
E32. Representation "< Transportation Status (Delivery Conformation)"
E33. Representation "Forwarding Instructions (Packing List) >"
E34. BusinessObject "Party Directory"
E35. Grouping "Shippers (Frieght Forwarders/Carriers)"
E36. Label "FedExpress Freight 1234 Fed Street, Fed, FL 11111 (689)123-1234"
E37. Representation "< Bill of Lading"
E38. BusinessActor "FedExpress" (di dalam E35)
E39. BusinessActor "Freddy Forwarder" (di dalam E35)
E40. BusinessObject "Journal (All 8 Credential Types)"
E41. Label "DHLorries Freight 1234 Ech Road Ech, NY 23456 (212) 123-1234"
E42. BusinessActor "DHLorries" (di dalam E35)
E43. BusinessActor "Darryl Forwarder" (di dalam E35)
E44. Representation "< Waybill"
E45. BusinessActor "UPPronto" (di dalam E35)
E46. BusinessActor "Ursala Forwarder" (di dalam E35)
E47. Label "UPProto Freight 1234 Proto Place Pronto, PA 13579 (215) 123-1234"
E48. Representation "< Transportation Status (Delivery Conformation)"
E49. Representation "< Invoice"
E50. Label "References: http://docs.oasis-open.org/ubl/os-UBL-2.2/UBL-2.2.html#S-QUOTATION http://docs.oasis-open.org/ubl/os-UBL-2.2/UBL-2.2.html#S-ORDERING-POST-AWARD http://docs.oasis-open.org/ubl/os-UBL-2.2/UBL-2.2.html#S-TRANSPORT"

Hubungan:
R1. Access dengan accessType=Write dari E5 ke E27
R2. Triggering dari E5 ke E7 "Accepted Order"
R3. Access dengan accessType=Write dari E6 ke E1
R4. Access dengan accessType=Write dari E6 ke E8
R5. Access dengan accessType=Write dari E6 ke E16
R6. Access dengan accessType=Write dari E7 ke E33
R7. Access dengan accessType=Write dari E7 ke E37
R8. Access dengan accessType=Write dari E7 ke E29
R9. Access dengan accessType=Write dari E7 ke E30
R10. Access dengan accessType=Write dari E7 ke E31
R11. Access dengan accessType=Write dari E7 ke E44
R12. Access dengan accessType=Write dari E7 ke E32
R13. Access dengan accessType=Write dari E7 ke E48
R14. Access dengan accessType=Write dari E39 ke E29
R15. Access dengan accessType=Write dari E39 ke E30
R16. Access dengan accessType=Write dari E39 ke E31
R17. Access dengan accessType=Write dari E39 ke E32
R18. Access dengan accessType=Write dari E28 ke E1
R19. Access dengan accessType=Write dari E28 ke E8
R20. Access dengan accessType=Write dari E28 ke E16
R21. Access dengan accessType=Write dari E28 ke E27
R22. Access dengan accessType=Write dari E28 ke E33
R23. Access dengan accessType=Write dari E28 ke E37
R24. Access dengan accessType=Write dari E28 ke E44
R25. Access dengan accessType=Write dari E28 ke E48
