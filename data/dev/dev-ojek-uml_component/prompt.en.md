Ojek online is a small regional ride-hailing platform with a passenger app and a back end made of several services. The back end has a ride service that coordinates trips, a matching service that finds nearby drivers, a payment service that talks to the wallet, and a maps adapter that wraps an external map provider.

Create a UML component diagram of the ride-hailing platform.

The components are "Passenger App", "Ride Service", "Matching Service", "Payment Service" and "Maps Adapter". Each component offers or needs small interfaces, drawn as separate nodes. "Ride Service" provides the interface "IRideRequest", "Matching Service" provides "IMatching", "Payment Service" provides "IPayment", and "Maps Adapter" provides "IMap". The "Passenger App" requires "IRideRequest". "Ride Service" requires "IMatching" and "IPayment", and "Matching Service" requires "IMap".

The components are also connected by assembly links, each starting from the component that uses the other. "Passenger App" is assembled with "Ride Service". "Ride Service" is assembled with "Matching Service" and with "Payment Service". "Matching Service" is assembled with "Maps Adapter".
