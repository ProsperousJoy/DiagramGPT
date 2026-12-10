Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 9 relationships.
Title: TBS Policies

Elements:
E1. Container "Established GC Policies"
E2. Principle "Directive on Policy on the Planning and Management of Investments" (inside E1)
E3. Principle "Government of Canada Digital Standards" (inside E1)
E4. Principle "Directive on Management of Information Technology" (inside E1)
E5. Driver "Mandatory Procedures for Concept Cases for Digital Projects" (inside E1)
E6. Requirement "Leverage open standards and embrace leading practices, including the use of open source software where appropriate" (inside E1)
E7. Driver "Use open standards and solutions" (inside E1)
E8. Driver "Mandatory Procedures for Enterprise Architecture Assessment" (inside E1)
E9. Requirement "C.2.3.8.1 Use open standards and open source software first" (inside E1)
E10. Requirement "D.2.2.1.4.2 Leveraging open source tools and frameworks to implement the API where possible." (inside E1)
E11. Container "Open Source Software Standard"
E12. Constraint "Concept Case" (inside E11)
E13. Constraint "Use open standards and open software first" (inside E11)

Relationships:
R1. Association from E3 to E7 "Associated"
R2. Influence from E5 to E12 "Influences"
R3. Association from E6 to E7
R4. Association from E8 to E9
R5. Influence from E8 to E13 "Influences"
R6. Association from E8 to E10
R7. Association from E2 to E5 "Associated"
R8. Influence from E7 to E13 "Influences"
R9. Association from E4 to E8 "Associated"
