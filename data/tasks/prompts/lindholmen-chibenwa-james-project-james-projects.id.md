Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 65 elemen dan 26 hubungan.
Judul: james-projects

Elemen:
E1. Package "org.apache.james:util"
E2. Class "james-server-util" (di dalam E1)
E3. Package "org.apache.james:server"
E4. Class "james-server-imapserver" (di dalam E3)
E5. Class "james-server-pop3server" (di dalam E3)
E6. Class "james-server-smtpserver" (di dalam E3)
E7. Class "james-server-lmtpserver" (di dalam E3)
E8. Class "james-server-remotemanager" (di dalam E3)
E9. Class "james-server-netty-socket" (di dalam E3)
E10. Package "org.apache.james:protocols"
E11. Interface "apache-james-protocols-api" (di dalam E10)
E12. Class "apache-james-protocols-impl" (di dalam E10)
E13. Class "apache-james-protocols-smtp" (di dalam E10)
E14. Package "org.apache.james:spool"
E15. Interface "apache-james-queue-api" (di dalam E14)
E16. Class "apache-james-mailetcontainer-library" (di dalam E14)
E17. Interface "apache-james-mailetcontainer-api" (di dalam E14)
E18. Class "apache-james-mailets" (di dalam E14)
E19. Class "apache-james-queue-activemq" (di dalam E14)
E20. Class "apache-james-mailetcontainer-camel" (di dalam E14)
E21. Class "apache-james-queue-jms" (di dalam E14)
E22. Package "org.apache.james:container"
E23. Class "james-server-container-spring" (di dalam E22)
E24. Class "james-server-container-guice" (di dalam E22)
E25. Class "james-server-container-karaf" (di dalam E22)
E26. Package "org.apache.james:user"
E27. Class "james-server-user-library" (di dalam E26)
E28. Class "james-server-user-jpa" (di dalam E26)
E29. Interface "james-server-user-api" (di dalam E26)
E30. Class "james-server-user-jcr" (di dalam E26)
E31. Class "james-server-user-ldap" (di dalam E26)
E32. Class "james-server-user-file" (di dalam E26)
E33. Package "org.apache.james:mailbox"
E34. Interface "apache-james-mailbox-api" (di dalam E33)
E35. Class "apache-james-mailbox-library" (di dalam E33)
E36. Class "apache-james-mailbox-jcr" (di dalam E33)
E37. Class "apache-james-mailbox-jpa" (di dalam E33)
E38. Class "apache-james-mailbox-memory" (di dalam E33)
E39. Class "apache-james-mailbox-tool" (di dalam E33)
E40. Package "org.apache.james:domainlist"
E41. Class "apache-james-domainlist-library" (di dalam E40)
E42. Interface "apache-james-domainlist-api" (di dalam E40)
E43. Class "apache-james-domain-xml" (di dalam E40)
E44. Class "apache-james-domainlist-jdbc" (di dalam E40)
E45. Class "apache-james-domainlist-jpa" (di dalam E40)
E46. Package "org.apache.james:core"
E47. Class "james-server-core-library" (di dalam E46)
E48. Interface "james-server-core-api" (di dalam E46)
E49. Class "james-server-core-function" (di dalam E46)
E50. Package "org.apache.james:dnsservice"
E51. Interface "james-server-dnsservice-api" (di dalam E50)
E52. Class "james-server-dnsservice-dnsjava" (di dalam E50)
E53. Package "org.apache.james:mail"
E54. Interface "james-server-mail-api" (di dalam E53)
E55. Class "james-server-mail-library" (di dalam E53)
E56. Class "james-server-mail-file" (di dalam E53)
E57. Class "james-server-mail-jdbc" (di dalam E53)
E58. Class "james-server-mail-jcr" (di dalam E53)
E59. Package "org.apache.james:store"
E60. Package "org.apache.james:test"
E61. Class "apache-james-imap-protocol-tester" (di dalam E60)
E62. Package "org.apache.james:imap"
E63. Class "apache-james-imap-processor" (di dalam E62)
E64. Class "apache-james-imap-message" (di dalam E62)
E65. Interface "apache-james-imap-api" (di dalam E62)

Hubungan:
R1. Dependency dari E16 ke E18
R2. Realization dari E12 ke E11
R3. Dependency dari E6 ke E9
R4. Dependency dari E7 ke E6
R5. Dependency dari E5 ke E9
R6. Dependency dari E4 ke E9
R7. Dependency dari E8 ke E9
R8. Realization dari E47 ke E48
R9. Dependency dari E16 ke E19
R10. Dependency dari E17 ke E15
R11. Dependency dari E3 ke E10 "smtp"
R12. Dependency dari E10 ke E46 "queue"
R13. Dependency dari E14 ke E59 "store"
R14. Dependency dari E59 ke E26 "crudq"
R15. Dependency dari E59 ke E40 "crudq"
R16. Dependency dari E59 ke E53 "crudq"
R17. Dependency dari E59 ke E33 "crudq"
R18. Dependency dari E16 ke E20
R19. Dependency dari E19 ke E21
R20. Dependency dari E60 ke E62 "test-imap"
R21. Dependency dari E3 ke E62 "imap"
R22. Dependency dari E62 ke E59 "process"
R23. Realization dari E64 ke E65
R24. Dependency dari E63 ke E64
R25. Dependency dari E14 ke E46 "dequeue"
R26. Dependency dari E59 ke ?
