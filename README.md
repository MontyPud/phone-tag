# Phone Tag

A camera tag game for phones. Players wear printed striped headbands (code v3, players 1–18). They point their phone's camera at someone else's band and press Fire. The page reads the band under the crosshair and tells that player's phone it was hit.

Play at https://montypud.github.io/phone-tag/ once GitHub Pages is switched on for this repository (Settings → Pages → Branch: main, /root).

- Everything is in `index.html`, including the band reader and the MQTT.js library (5.10.1, MIT licence).
- Phones pass hits to each other through a free public MQTT server: EMQX by default, with HiveMQ as a backup.
- Messages travel on topics named after the game code. Anyone who knows the code can see them, so use first names only.
- No pictures leave the phone.
