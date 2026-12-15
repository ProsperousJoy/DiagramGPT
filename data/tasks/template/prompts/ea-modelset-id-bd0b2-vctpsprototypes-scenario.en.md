Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 50 elements and 25 relationships.
Title: VCTPSPrototypes Scenario

Elements:
E1. Representation "Request for Quotation (RFQ) >"
E2. Grouping "Suppliers"
E3. Label "Mary's Market Garden 1234 Mary Street, Mary ,MA 12345 (212) 123-1234"
E4. BusinessActor "Mary's Market Garden" (inside E2)
E5. BusinessActor "Mark Accounting" (inside E2)
E6. BusinessActor "Melanie Sales" (inside E2)
E7. BusinessActor "Mo Shipping" (inside E2)
E8. Representation "< Quotation (Quote)"
E9. Label "David's Cabbages 1234 David Road David, DE 23456 (302) 123-1234"
E10. BusinessActor "David's Cabbages" (inside E2)
E11. BusinessActor "Darla Accounting" (inside E2)
E12. BusinessActor "Dean Sales" (inside E2)
E13. BusinessActor "Donna Shipping" (inside E2)
E14. Label "Cabbages, USD$20.80 cwt Carrots, USD$28.90 cwt Cauliflower, USD$39.10 cwt"
E15. BusinessObject "Item Catalog"
E16. Representation "Purchase Order (Order) >"
E17. BusinessActor "Paul's Produce" (inside E2)
E18. BusinessActor "Pat Accounting" (inside E2)
E19. BusinessActor "Peter Sales" (inside E2)
E20. BusinessActor "Polly Shipping" (inside E2)
E21. Label "ABC Grocery 1234 ABC Street, ABC, AL 12345 (205) 123-1234"
E22. Label "Paul's Produce 1234 Paul Place Paul, PA 13579 (215) 123-1234"
E23. BusinessObject "Legal Entity Register"
E24. Grouping "Buyer"
E25. BusinessActor "ABC Grocery" (inside E24)
E26. BusinessObject "Financial Account Register"
E27. Representation "< Order Acceptance(Confirmation)"
E28. BusinessActor "Bob Buyer" (inside E24)
E29. Representation "Forwarding Instructions (Packing List) >"
E30. Representation "< Bill of Lading"
E31. Representation "< Waybill"
E32. Representation "< Transportation Status (Delivery Conformation)"
E33. Representation "Forwarding Instructions (Packing List) >"
E34. BusinessObject "Party Directory"
E35. Grouping "Shippers (Frieght Forwarders/Carriers)"
E36. Label "FedExpress Freight 1234 Fed Street, Fed, FL 11111 (689)123-1234"
E37. Representation "< Bill of Lading"
E38. BusinessActor "FedExpress" (inside E35)
E39. BusinessActor "Freddy Forwarder" (inside E35)
E40. BusinessObject "Journal (All 8 Credential Types)"
E41. Label "DHLorries Freight 1234 Ech Road Ech, NY 23456 (212) 123-1234"
E42. BusinessActor "DHLorries" (inside E35)
E43. BusinessActor "Darryl Forwarder" (inside E35)
E44. Representation "< Waybill"
E45. BusinessActor "UPPronto" (inside E35)
E46. BusinessActor "Ursala Forwarder" (inside E35)
E47. Label "UPProto Freight 1234 Proto Place Pronto, PA 13579 (215) 123-1234"
E48. Representation "< Transportation Status (Delivery Conformation)"
E49. Representation "< Invoice"
E50. Label "References: http://docs.oasis-open.org/ubl/os-UBL-2.2/UBL-2.2.html#S-QUOTATION http://docs.oasis-open.org/ubl/os-UBL-2.2/UBL-2.2.html#S-ORDERING-POST-AWARD http://docs.oasis-open.org/ubl/os-UBL-2.2/UBL-2.2.html#S-TRANSPORT"

Relationships:
R1. Access with accessType=Write from E5 to E27
R2. Triggering from E5 to E7 "Accepted Order"
R3. Access with accessType=Write from E6 to E1
R4. Access with accessType=Write from E6 to E8
R5. Access with accessType=Write from E6 to E16
R6. Access with accessType=Write from E7 to E33
R7. Access with accessType=Write from E7 to E37
R8. Access with accessType=Write from E7 to E29
R9. Access with accessType=Write from E7 to E30
R10. Access with accessType=Write from E7 to E31
R11. Access with accessType=Write from E7 to E44
R12. Access with accessType=Write from E7 to E32
R13. Access with accessType=Write from E7 to E48
R14. Access with accessType=Write from E39 to E29
R15. Access with accessType=Write from E39 to E30
R16. Access with accessType=Write from E39 to E31
R17. Access with accessType=Write from E39 to E32
R18. Access with accessType=Write from E28 to E1
R19. Access with accessType=Write from E28 to E8
R20. Access with accessType=Write from E28 to E16
R21. Access with accessType=Write from E28 to E27
R22. Access with accessType=Write from E28 to E33
R23. Access with accessType=Write from E28 to E37
R24. Access with accessType=Write from E28 to E44
R25. Access with accessType=Write from E28 to E48
