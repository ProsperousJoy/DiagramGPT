Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 28 elements and 13 relationships.
Title: Security Pattern Impersonation

Elements:
E1. Label "Impersonation Following the reception of the EI-AC (something the user has), the threat agent had two piece of information required to create an account and impersonating someone else with the social insurance number information obtained on the dark web (something the user knows). The threat agent was potentially able to: • Impersonate a user and change his personal information (banking information, address, security question and answers, etc.); • Apply for Employment Insurance (when CERB wasn’t available); • Apply for Canada Emergency Response Benefit through CRA Linkages; • Change the banking information of pensioners; • Apply for Grants; • Submit Record of Employment for given social insurance numbers; • Change employers contact information."
E2. Grouping "Threat Agents"
E3. Grouping "Loss Events"
E4. Grouping "Threat Events"
E5. BusinessEvent "<<Loss Event>> Fraudulent Payment" (inside E3)
E6. BusinessEvent "<<Threat Event>> MSCA Account takeover" (inside E4)
E7. Assessment "Risk"
E8. BusinessRole "<<Threat Agent>> Td3 - Adversary with minimal resources who is willing to take significant risk (e.g., unsophisticated hackers)"
E9. BusinessEvent "<<Loss Event>> Trust / Client Confidence" (inside E3)
E10. BusinessEvent "<<Threat Event>> Application for Benefit (CERB & EI)" (inside E4)
E11. Goal "Control Objective"
E12. BusinessEvent "<<Threat Event>> EI/CPP/OAS personal information changes" (inside E4)
E13. Requirement "Security Requirement"
E14. Principle "Security Principle"
E15. BusinessRole "<<Threat Agent>> Td4 : Sophisticated adversary with moderate resources who is willing to take little risk (e.g., organized crime, sophisticated hackers, international corporations)"
E16. Requirement "Control Measure"
E17. Grouping "Vunerabilities"
E18. Assessment "<<Vunerability>> Single factor of authentication" (inside E17)
E19. Assessment "<<Vunerability>> No bot detection" (inside E17)
E20. Grouping "Implemented Control Measures"
E21. Assessment "<<Vunerability>> No risk based authentication" (inside E17)
E22. BusinessService "Implemented Control Measure" (inside E20)
E23. ApplicationService "Implemented Control Measure" (inside E20)
E24. TechnologyService "Implemented Control Measures" (inside E20)
E25. Grouping "Assets at Risk"
E26. Resource "<<Asset at Risk>> Data" (inside E25)
E27. Resource "<<Asset at Risk>> Reputation" (inside E25)
E28. Resource "<<Asset at Risk>> Finacial" (inside E25)

Relationships:
R1. Triggering from E2 to E4
R2. Association from E11 to E7
R3. Realization from E13 to E11
R4. Specialization from E16 to E13
R5. Realization from E16 to E14
R6. Realization from E20 to E16
R7. Influence from E20 to E17
R8. Realization from E14 to E11
R9. Association from E17 to E25
R10. Association from E25 to E20
R11. Association from E4 to E17
R12. Triggering from E4 to E3
R13. Influence from E3 to E7
