# Phone Tag

A camera tag game for phones. Players wear printed striped headbands (code v3, players 1–18). They point their phone's camera at someone else's band and press Fire. The page reads the band under the crosshair and tells that player's phone it was hit.

Play at https://montypud.github.io/phone-tag/ once GitHub Pages is switched on for this repository (Settings → Pages → Branch: main, /root).

- Everything is in `index.html`, including the band reader and the PeerJS library (1.5.4, MIT licence).
- The phones connect directly to each other. PeerJS's free public server only introduces them.
- No pictures leave the phone.
