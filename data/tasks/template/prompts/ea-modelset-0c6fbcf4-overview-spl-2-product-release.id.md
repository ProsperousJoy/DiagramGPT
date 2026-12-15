Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 32 elemen dan 8 hubungan.
Judul: Overview - SPL.2 Product Release

Elemen:
E1. Outcome "SPL.2.O.1 The contents of the product release are determined"
E2. Outcome "SPL.2.O.2 The release is assembled from configured items"
E3. Outcome "SPL.2.O.3 The release documentation is defined and produced"
E4. Outcome "SPL.2.O.4 The release delivery mechanism and media are determined"
E5. Outcome "SPL.2.O.5 Release approval is effected against defined criteria"
E6. Outcome "SPL.2.O.6 The product release is made available to the intended customer"
E7. Outcome "SPL.2.O.7 Confirmation of release is obtained"
E8. BusinessFunction "SPL.2 Product Release"
E9. BusinessObject "08-16 Release plan"
E10. Label "This view describes SPL.2 Product Release Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E11. BusinessProcess "SPL.2.BP1 Define the functional content of releases" (di dalam E8)
E12. BusinessProcess "SPL.2.BP8 Identify the packaging for the release media" (di dalam E8)
E13. BusinessObject "11-03 Product release information"
E14. BusinessProcess "SPL.2.BP2 Define release products" (di dalam E8)
E15. BusinessProcess "SPL.2.BP9 Define and produce the product release documentation/release notes" (di dalam E8)
E16. BusinessObject "11-04 Product release package"
E17. BusinessProcess "SPL.2.BP3 Establish a product release classification and numbering scheme" (di dalam E8)
E18. BusinessProcess "SPL.2.BP10 Ensure product release approval before delivery" (di dalam E8)
E19. BusinessObject "11-07 Temporary solution"
E20. BusinessProcess "SPL.2.BP4 Define the build activities and build environment" (di dalam E8)
E21. BusinessProcess "SPL.2.BP11 Ensure consistency" (di dalam E8)
E22. BusinessObject "13-06 Delivery record"
E23. BusinessProcess "SPL.2.BP5 Build the release from configured items" (di dalam E8)
E24. BusinessProcess "SPL.2.BP12 Provide a release note" (di dalam E8)
E25. Label "O. vs. BP. vs. WP. - SPL.2 Product Release"
E26. BusinessObject "13-13 Product release approval record"
E27. BusinessProcess "SPL.2.BP6 Communicate the type, service level and duration of support for a release" (di dalam E8)
E28. BusinessProcess "SPL.2.BP13 Deliver the release to the intended customer" (di dalam E8)
E29. Label "Overview - Process Reference Model"
E30. BusinessObject "15-03 Configuration status report"
E31. BusinessProcess "SPL.2.BP7 Determine the delivery media type for the release" (di dalam E8)
E32. BusinessObject "18-06 Product release criteria"

Hubungan:
R1. Access dengan accessType=Write dari E8 ke E9
R2. Access dengan accessType=Write dari E8 ke E13
R3. Access dengan accessType=Write dari E8 ke E16
R4. Access dengan accessType=Write dari E8 ke E19
R5. Access dengan accessType=Write dari E8 ke E22
R6. Access dengan accessType=Write dari E8 ke E26
R7. Access dengan accessType=Write dari E8 ke E30
R8. Access dengan accessType=Write dari E8 ke E32
