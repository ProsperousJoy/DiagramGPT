Modelkan teks berikut sebagai diagram komponen UML.

# Struktur

Klien MQTT terhubung ke broker MQTT mana pun. Setiap koneksi, subscription, dan publish pada broker divalidasi oleh SiloHost.
Setiap broker meneruskan pesan yang diterima dari klien-kliennya ke broker lain, melalui satu koneksi MQTT per broker.
