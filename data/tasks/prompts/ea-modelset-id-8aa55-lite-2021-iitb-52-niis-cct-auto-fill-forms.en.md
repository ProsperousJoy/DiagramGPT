Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 9 relationships.
Title: Lite-2021-IITB-52 NIIS-CCT Auto-Fill Forms

Elements:
E1. Label "Lite-2021-IITB-52 NIIS Pensions Web Service for Pensions OAS and CPP Letters"
E2. Assessment "EA Assessment"
E3. Label "EA Assessment Due: 2022-05-03"
E4. Outcome "Eliminate Manual Entry, Speed Up Pension Letter Generation"
E5. Outcome "Extract NIIS Case Data, Load Into ACS/CCT Letter (Based On NIIS Case Number)"
E6. Assessment "Manual, Outdated Process"
E7. Resource "NIIS Business Requirements For CCT Pension Forms (2022)"
E8. Outcome "Modernize Process of Creating Pensions Letters"
E9. Outcome "Enable Bulk Printing of Letters / Questionnaires"
E10. Node "Labour Market Impact Assessment"
E11. Node "National Integrity Investigation System (NIIS)"
E12. Node "Corporate Correspondence Tool (CCT) EngageOne System"
E13. ApplicationInterface "NIIS - Intranet Web"
E14. SystemSoftware "NIIS - Oracle DB" (inside E11)
E15. Node "Canada’s Volunteer Awards"
E16. TechnologyService "CCT EngageOne Editor" (inside E12)
E17. TechnologyService "Fetch Previously Delivered PDF Copy" (inside E12)
E18. TechnologyService "Form-Based Fields Data Service"
E19. TechnologyService "NIIS - Web Service" (inside E11)
E20. SystemSoftware "NIIS - Mainframe DB" (inside E11)
E21. ApplicationInterface "NIIS - Mainframe Online"
E22. TechnologyService "Update Saved Forms Not Yet Sent" (inside E12)
E23. TechnologyService "Delete Forms Not Confirmed Delivered" (inside E12)
E24. Node "Integrity Case Management System"
E25. ApplicationInterface "<<NEW>> NIIS Screen for CCT Templates"
E26. DataObject "NIIS - Mainframe Reports"

Relationships:
R1. Access with accessType=Write from E11 to E26
R2. Realization from E11 to E13
R3. Realization from E11 to E21
R4. Realization from E11 to E25
R5. Flow from E11 to E18
R6. Association from E12 to E10
R7. Association from E12 to E15
R8. Association from E12 to E24
R9. Flow from E18 to E12
