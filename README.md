# Phone Tag

A camera tag game for phones. Players wear printed striped headbands (code v3, players 1–18). They point their phone's camera at someone else's band and press Fire. The page reads the band under the crosshair and tells that player's phone it was hit.

Play at https://montypud.github.io/phone-tag/ once GitHub Pages is switched on for this repository (Settings → Pages → Branch: main, /root).

- Everything is in `index.html`, including the band reader and the MQTT.js library (5.10.1, MIT licence).
- Phones pass hits to each other through a free public MQTT server: EMQX by default, with HiveMQ as a backup.
- Messages travel on topics named after the game code. Anyone who knows the code can see them, so use first names only.
- No pictures leave the phone.

## Game rules so far
- Everyone starts with 3 lives. A hit costs a life, and the player who was hit is safe for 3 seconds. While safe they can't be hit, and they can't shoot either.
- With no lives left you're out: your Fire button only scans QR codes.
- Guns: settings for each gun (ammo, reload time, time between shots, hit-zone size, sound) sit in GUNS near the top of the game code. The first gun, the Blaster, has 6 rounds, a 5-second reload and 0.3 seconds between shots.
- Reload: point the camera at the floor and hold the button for the reload time. When out of ammo, holding the button while not pointing down shows a "Point at the floor" warning; lifting the phone mid-reload shows it again and restarts the count. Letting go cancels. On phones with no tilt sensor, just hold the button.
- The game screen is landscape: camera on the left, controls on the right.
- QR pick-ups: the codes the game reacts to are listed in the "QR code register" in the design doc. So far there is one, `PT:REFILL-LIVES`, which gives the scanner all 3 lives back. A printable copy is in `print/`.
- Practice mode has an eye-test chart setting that turns one photo of the chart into a reading range for 50 mm and 80 mm bands.
