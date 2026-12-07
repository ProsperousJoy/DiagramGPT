# Puskesmas Kenanga (Yogyakarta)

Puskesmas Kenanga is a fictional community health centre (puskesmas) serving a district of Yogyakarta. It runs a weekday outpatient clinic; most patients are members of the national health insurance scheme run by BPJS Kesehatan.

## People and roles
A Registration Officer works at the front desk. One or more Doctors examine patients. A Pharmacist runs the pharmacy. A cashier takes payment from patients who are not insured. The Doctor and Pharmacist are staff members with a staff record.

## Outpatient process
A patient arrives and is called to the registration desk. The Registration Officer checks the ID card and the BPJS card. The officer asks the BPJS Kesehatan system for an eligibility check, and BPJS Kesehatan returns an eligibility result. If the BPJS card is valid, the visit is registered; if it is not valid, the patient pays at the cashier as a general patient. The patient is then sent to a Doctor. The Doctor examines the patient, then writes the prescription and records the diagnosis; these two steps can be done in parallel. The Doctor saves the prescription in SIMPUS and the Pharmacist retrieves it there, then dispenses the medicine. If a medicine is out of stock, the patient is referred to an outside pharmacy instead. Finally the Pharmacist explains how to use the medicine and the visit is completed.

A prescription is first issued by the Doctor, then in preparation at the pharmacy, then dispensed. It can also be cancelled by the Doctor before preparation, or referred out when stock is empty.

## Information kept
The centre keeps a patient record (NIK, name), a visit record for every visit, the BPJS membership of the patient (card number, status), prescriptions, and the medicines they contain. Each prescription has several prescription items, and each item refers to one medicine. The pharmacy keeps the medicine stock.

## External parties
BPJS Kesehatan confirms membership and receives claims. Dinas Kesehatan, the city health office, receives a monthly report prepared from the centre's data.

## IT systems
All work is done in SIMPUS, the puskesmas information system app, used at the registration desk, the doctor rooms and the pharmacy. A BPJS integration component of SIMPUS performs the eligibility check through a secure internet connection. A report exporter component produces the monthly report for Dinas Kesehatan. SIMPUS stores its data in a patient database on the Local Server in the back office. The Local Server runs a database server, which offers a database service to SIMPUS. Seen from the business side, SIMPUS supports the Register patient process with a registration service, and the Registration Officer carries out that process, which realises the outpatient registration service for the patient.
