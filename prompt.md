modify the docs "Salinan dari Project KRPA_001_109_116" using API key from API folder.
berikut modifikasi yang diperlukan:

2.2 Tawarn Solusi
-   Saya tidak berencana menggunakan drone komersial. Karena GFT ini berupa gagasan yang dapat direalisasikan jangka panjang, Drone yang dibuat pada projek ini berupa drone kustomisasi. Kamu dapat menyebutkan merk seperti DJI atau yang lain hanya sebagai referensi. 
-   Pipelinenya dariku kurang lebih begini: Terdapat 2 drone, Surveillance(A) dan Action(B) (buat nama yg bagus selain ini hahah for now lets say A and B). Drone A untuk memantau menggunakan kamera thermal dan atau RGBD cam  dan sensor lain yang kemudian akan melaporkan pada gcs terkait penemuannya. Drone B kemudian akan bereaksi menuju lokasi tersebut dengan membawa tools yang sesuai dengan lahan apa yang terbakar (ball extinguisher jika bukan Peat dan water sprayer jika gambut dan kemudian petugas menuju lokasi untuk menggunakan water inject jika diperlukan). Setelah selesai dilakukan pemadaman, Drone A tetap surveillance dan Drone B melakukan seeding pada lahan sebelumnya dengan timing sesuai. Drone B punya mounting Detachable untuk menggangti meknisme extinguisher serta ke mode seeding. Di sini aku
- IoT yang digunakan adalah Sensor CO/CO₂ + LoRaWAN network untuk 
komunikasi antar node serta akumulasi data ke Ground control system.Serta self sustainable node ditopang oleh Thermoelectric Generators (TEG) — Gradien Suhu Tanah-Udara & Batang Pohon (baca file /home/jundial/KIM26/Riset/riset_power_supply_iot_hutan.md)
- Jika diperlukan diagram atau flowchart atau gambar visualisasi, sedikan space dan panggil dengan numbering (contoh: gambar 2.1 diagram arsitektur sistem)
- untuk diagram, buat satu file md berisi flowchart / diagram yang ditulis dalam kode mermaid untuk selanjutnya akan aku render. untk gambar, beri tahu saja pada md tersebut gambar apa yg diperlukan untuk memperjelas gagasan

