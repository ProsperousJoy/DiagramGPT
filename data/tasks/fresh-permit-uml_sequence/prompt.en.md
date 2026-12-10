The Investment and One-Stop Integrated Service Office (DPMPTSP) of Sleman Regency processes building permit applications through the Permit Portal. Create a UML sequence diagram of one permit from submission to publication, showing the messages in order.

The participants are the actors "Applicant", "Technical verifier" and "Field inspector", and the lifelines "Permit Portal", "Document Management System", "Regional Bank", "E-Signature Service" and "OSS System".

The messages run in this order. (1) The "Applicant" sends "Submit application" to the "Permit Portal". (2) The portal sends "Store documents" to the "Document Management System", which returns "Document ID" (3). (4) The portal asynchronously sends "Notify verification task" to the "Technical verifier", who replies with "Record verification result" (5). (6) The portal asynchronously sends "Assign inspection" to the "Field inspector", who sends "Upload inspection report" (7) back to the portal. (8) The portal asynchronously sends "Send payment bill" to the Applicant, who sends "Pay retribution" (9) to the "Regional Bank". The bank asynchronously sends "Confirm payment" (10) to the portal.

The portal then sends "Request signature" (11) to the "E-Signature Service", which returns "Signed permit" (12). The portal sends "Archive permit" (13) to the Document Management System and "Update permit status" (14) to the "OSS System". Finally, it asynchronously sends "Notify permit issued" (15) to the Applicant.

The loop fragment "[until documents complete]" frames the document exchange, and the alternative fragment "[payment confirmed]" frames the payment exchange.
