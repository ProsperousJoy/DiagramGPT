# Motorcycle ride-hailing (ojek online)

Ojek online services carry one passenger on a motorbike over short urban distances. This domain describes a small regional ride-hailing platform with a passenger app, a driver app and a back end made of several services.

A passenger opens the app, enters a destination, and sees a fare estimate. If the fare is not acceptable the passenger changes the destination; otherwise the passenger requests a ride. A matching service looks for nearby drivers and offers the ride to one of them. The driver reviews pickup point and fare and either accepts or declines. After acceptance the driver rides to the pickup point while the passenger follows the driver on a map, then both travel to the destination. The driver starts and ends the trip in the app. The fare is debited from the passenger's wallet, a receipt is produced and the passenger may rate the driver. Afterwards the driver's status returns to available.

The back end is split into a ride service that coordinates trips, a matching service, a payment service that talks to the wallet and a maps adapter that wraps an external map provider. These services expose small interfaces (ride request, matching, payment, map). Diagrams for this domain cover the driver's decision process, the message exchange of one ride, the passenger activity flow and the component structure.
