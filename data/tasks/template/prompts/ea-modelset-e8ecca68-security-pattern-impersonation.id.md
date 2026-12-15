Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 28 elemen dan 13 hubungan.
Judul: Security Pattern Impersonation

Elemen:
E1. Label "Impersonation Following the reception of the EI-AC (something the user has), the threat agent had two piece of information required to create an account and impersonating someone else with the social insurance number information obtained on the dark web (something the user knows). The threat agent was potentially able to: • Impersonate a user and change his personal information (banking information, address, security question and answers, etc.); • Apply for Employment Insurance (when CERB wasn’t available); • Apply for Canada Emergency Response Benefit through CRA Linkages; • Change the banking information of pensioners; • Apply for Grants; • Submit Record of Employment for given social insurance numbers; • Change employers contact information."
E2. Grouping "Threat Agents"
E3. Grouping "Loss Events"
E4. Grouping "Threat Events"
E5. BusinessEvent "<<Loss Event>> Fraudulent Payment" (di dalam E3)
E6. BusinessEvent "<<Threat Event>> MSCA Account takeover" (di dalam E4)
E7. Assessment "Risk"
E8. BusinessRole "<<Threat Agent>> Td3 - Adversary with minimal resources who is willing to take significant risk (e.g., unsophisticated hackers)"
E9. BusinessEvent "<<Loss Event>> Trust / Client Confidence" (di dalam E3)
E10. BusinessEvent "<<Threat Event>> Application for Benefit (CERB & EI)" (di dalam E4)
E11. Goal "Control Objective"
E12. BusinessEvent "<<Threat Event>> EI/CPP/OAS personal information changes" (di dalam E4)
E13. Requirement "Security Requirement"
E14. Principle "Security Principle"
E15. BusinessRole "<<Threat Agent>> Td4 : Sophisticated adversary with moderate resources who is willing to take little risk (e.g., organized crime, sophisticated hackers, international corporations)"
E16. Requirement "Control Measure"
E17. Grouping "Vunerabilities"
E18. Assessment "<<Vunerability>> Single factor of authentication" (di dalam E17)
E19. Assessment "<<Vunerability>> No bot detection" (di dalam E17)
E20. Grouping "Implemented Control Measures"
E21. Assessment "<<Vunerability>> No risk based authentication" (di dalam E17)
E22. BusinessService "Implemented Control Measure" (di dalam E20)
E23. ApplicationService "Implemented Control Measure" (di dalam E20)
E24. TechnologyService "Implemented Control Measures" (di dalam E20)
E25. Grouping "Assets at Risk"
E26. Resource "<<Asset at Risk>> Data" (di dalam E25)
E27. Resource "<<Asset at Risk>> Reputation" (di dalam E25)
E28. Resource "<<Asset at Risk>> Finacial" (di dalam E25)

Hubungan:
R1. Triggering dari E2 ke E4
R2. Association dari E11 ke E7
R3. Realization dari E13 ke E11
R4. Specialization dari E16 ke E13
R5. Realization dari E16 ke E14
R6. Realization dari E20 ke E16
R7. Influence dari E20 ke E17
R8. Realization dari E14 ke E11
R9. Association dari E17 ke E25
R10. Association dari E25 ke E20
R11. Association dari E4 ke E17
R12. Triggering dari E4 ke E3
R13. Influence dari E3 ke E7
