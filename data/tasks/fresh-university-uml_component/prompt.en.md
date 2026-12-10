Universitas Cahaya Nusantara (UCN) runs its admission system on several connected components. Create a UML component diagram of how the PMB Portal is wired to the other systems.

The components are "PMB Portal", "SIAKAD", "Payment Gateway", "Document Storage", "Notification Service", "PDDikti Connector" and "Applicant Database". Each provided interface is drawn as a lollipop on its component and each required interface as a socket, and each assembly connects a required interface to a provided one.

"PMB Portal" requires four interfaces: "Payment API", "Storage API", "Notification API" and "Applicant Data". The provided "Payment API" belongs to "Payment Gateway", which is assembled to the portal through that interface. "Storage API" is provided by "Document Storage", "Notification API" by "Notification Service", and "Applicant Data" by "Applicant Database". Each of these four providers is assembled to "PMB Portal".

"PMB Portal" also requires the "Student API", which "SIAKAD" provides, and so the portal is assembled to SIAKAD. "SIAKAD" in turn requires the "Reporting API", which the "PDDikti Connector" provides, and SIAKAD is assembled to the PDDikti Connector.
