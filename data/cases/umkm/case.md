# Case: Kenanga Batik Online (UMKM, Surakarta)

Kenanga Batik is a small fictional online shop in Surakarta (Solo), Central Java. It sells hand-stamped batik shirts and fabric through a marketplace store and directly through a small Web Shop website. Regular customers also order via WhatsApp; the Admin enters those orders into the Web Shop.

## People and roles
Dewi, the Owner, sets prices and reads the monthly sales report. Rina is the Admin: she answers customers, checks incoming payments, keeps the stock numbers up to date and prints shipping labels. Agus is the Packer: he packs each parcel and hands it to the Courier when the pickup arrives.

## Order-to-delivery process
A Customer places an order on the marketplace, on the Web Shop or by WhatsApp. The Admin checks whether the Product is in stock. If it is, the item is reserved; if not, the Packer first restocks the item from the workshop shelf. The Customer pays by bank transfer or by QRIS e-wallet through the Payment Gateway. The Payment Gateway sends a payment confirmation to the Web Shop, and the Admin verifies the payment. An order that is not paid within 24 hours is cancelled.
After payment, the Admin prints a shipping label and updates the stock while the Packer packs the order. When both are finished, the Packer hands the parcel to the Courier, who picks it up, delivers it and returns a tracking number. The Customer can track the shipment. The order is then closed as delivered.

## Information kept
The shop keeps data about Products, Stock, Orders and their order items, Customers (name, phone, address), Payments (amount, method) and Shipments (tracking number, courier). An order moves through the states pending payment, paid, packed, shipped, delivered or cancelled.

## External parties
The Marketplace forwards its customers' orders. The Payment Gateway handles bank transfer and QRIS payments and is called through a Payment API. The Courier offers a Shipping API for pickup requests and tracking numbers.

## IT systems and infrastructure
The Web Shop is a simple online shop application with an Order Management function. It uses an Inventory App, which the Admin uses to maintain stock, through an internal Stock API. The Web Shop runs on a Cloud Server. The Cloud Server also hosts a MySQL Database that stores orders and customers as an Order Record and provides a Database Service to the Web Shop. The Web Shop requires the Payment API of the Payment Gateway and the Shipping API of the Courier, and the Inventory App provides the Stock API. The Order Fulfilment process, carried out by the Admin in the Order Handler role, delivers the Online Ordering service to Customers.
