Model the following as a UML component diagram.

# Structure

The MQTT clients connect to any MQTT broker. The brokers have every connection, subscription and publish validated by the SiloHost.
Each broker forwards the accepted messages of its clients to the other brokers, over one MQTT connection per broker.
