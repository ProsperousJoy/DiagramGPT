Draw the following UML diagram in UML XMI. It has 65 elements and 26 relationships.
Title: james-projects

Elements:
E1. Package "org.apache.james:util"
E2. Class "james-server-util" (inside E1)
E3. Package "org.apache.james:server"
E4. Class "james-server-imapserver" (inside E3)
E5. Class "james-server-pop3server" (inside E3)
E6. Class "james-server-smtpserver" (inside E3)
E7. Class "james-server-lmtpserver" (inside E3)
E8. Class "james-server-remotemanager" (inside E3)
E9. Class "james-server-netty-socket" (inside E3)
E10. Package "org.apache.james:protocols"
E11. Interface "apache-james-protocols-api" (inside E10)
E12. Class "apache-james-protocols-impl" (inside E10)
E13. Class "apache-james-protocols-smtp" (inside E10)
E14. Package "org.apache.james:spool"
E15. Interface "apache-james-queue-api" (inside E14)
E16. Class "apache-james-mailetcontainer-library" (inside E14)
E17. Interface "apache-james-mailetcontainer-api" (inside E14)
E18. Class "apache-james-mailets" (inside E14)
E19. Class "apache-james-queue-activemq" (inside E14)
E20. Class "apache-james-mailetcontainer-camel" (inside E14)
E21. Class "apache-james-queue-jms" (inside E14)
E22. Package "org.apache.james:container"
E23. Class "james-server-container-spring" (inside E22)
E24. Class "james-server-container-guice" (inside E22)
E25. Class "james-server-container-karaf" (inside E22)
E26. Package "org.apache.james:user"
E27. Class "james-server-user-library" (inside E26)
E28. Class "james-server-user-jpa" (inside E26)
E29. Interface "james-server-user-api" (inside E26)
E30. Class "james-server-user-jcr" (inside E26)
E31. Class "james-server-user-ldap" (inside E26)
E32. Class "james-server-user-file" (inside E26)
E33. Package "org.apache.james:mailbox"
E34. Interface "apache-james-mailbox-api" (inside E33)
E35. Class "apache-james-mailbox-library" (inside E33)
E36. Class "apache-james-mailbox-jcr" (inside E33)
E37. Class "apache-james-mailbox-jpa" (inside E33)
E38. Class "apache-james-mailbox-memory" (inside E33)
E39. Class "apache-james-mailbox-tool" (inside E33)
E40. Package "org.apache.james:domainlist"
E41. Class "apache-james-domainlist-library" (inside E40)
E42. Interface "apache-james-domainlist-api" (inside E40)
E43. Class "apache-james-domain-xml" (inside E40)
E44. Class "apache-james-domainlist-jdbc" (inside E40)
E45. Class "apache-james-domainlist-jpa" (inside E40)
E46. Package "org.apache.james:core"
E47. Class "james-server-core-library" (inside E46)
E48. Interface "james-server-core-api" (inside E46)
E49. Class "james-server-core-function" (inside E46)
E50. Package "org.apache.james:dnsservice"
E51. Interface "james-server-dnsservice-api" (inside E50)
E52. Class "james-server-dnsservice-dnsjava" (inside E50)
E53. Package "org.apache.james:mail"
E54. Interface "james-server-mail-api" (inside E53)
E55. Class "james-server-mail-library" (inside E53)
E56. Class "james-server-mail-file" (inside E53)
E57. Class "james-server-mail-jdbc" (inside E53)
E58. Class "james-server-mail-jcr" (inside E53)
E59. Package "org.apache.james:store"
E60. Package "org.apache.james:test"
E61. Class "apache-james-imap-protocol-tester" (inside E60)
E62. Package "org.apache.james:imap"
E63. Class "apache-james-imap-processor" (inside E62)
E64. Class "apache-james-imap-message" (inside E62)
E65. Interface "apache-james-imap-api" (inside E62)

Relationships:
R1. Dependency from E16 to E18
R2. Realization from E12 to E11
R3. Dependency from E6 to E9
R4. Dependency from E7 to E6
R5. Dependency from E5 to E9
R6. Dependency from E4 to E9
R7. Dependency from E8 to E9
R8. Realization from E47 to E48
R9. Dependency from E16 to E19
R10. Dependency from E17 to E15
R11. Dependency from E3 to E10 "smtp"
R12. Dependency from E10 to E46 "queue"
R13. Dependency from E14 to E59 "store"
R14. Dependency from E59 to E26 "crudq"
R15. Dependency from E59 to E40 "crudq"
R16. Dependency from E59 to E53 "crudq"
R17. Dependency from E59 to E33 "crudq"
R18. Dependency from E16 to E20
R19. Dependency from E19 to E21
R20. Dependency from E60 to E62 "test-imap"
R21. Dependency from E3 to E62 "imap"
R22. Dependency from E62 to E59 "process"
R23. Realization from E64 to E65
R24. Dependency from E63 to E64
R25. Dependency from E14 to E46 "dequeue"
R26. Dependency from E59 to ?
