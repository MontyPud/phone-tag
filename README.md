# Phone Tag

A camera tag game for phones. Players wear printed striped headbands (code v3, players 1–18). They point their phone's camera at someone else's band and press Fire. The page reads the band under the crosshair and tells that player's phone it was hit.

Play at https://montypud.github.io/phone-tag/ once GitHub Pages is switched on for this repository (Settings → Pages → Branch: main, /root).

- Everything is in `index.html`, including the band reader and the MQTT.js library (5.10.1, MIT licence).
- It also bundles qrcode-generator 1.4.4 by Kazuhiko Arase (MIT licence) to draw the join QR code.
- And Leaflet 1.9.4 (BSD 2-Clause licence) for the map, which shows OpenStreetMap's street map. OpenStreetMap asks for its credit ("© OpenStreetMap") to stay visible on the map; it's plain text in the corner, not a link.
- Phones pass hits to each other through a free public MQTT server: EMQX by default, with HiveMQ as a backup.
- Messages travel on topics named after a 4-character game code, scrambled with the game's secret key (see below). The code isn't shown on screen any more: players join only by QR code or link.
- No pictures leave the phone.

## Joining and privacy
- The lobby shows a QR code on every player's phone, not just the host's, with a "Share the join link" button (also in the game panel under "Let someone join this game"). Scan it with a phone's own camera app, or with "Scan the host's QR code" on the start page, or open a shared join link. Then press "Join the game".
- The QR code and link carry the game code and a secret key, after the `#`, which browsers never send to any server.
- Every game message is scrambled with that key (AES-GCM, using the browser's built-in Web Crypto) before it goes to the public message server, so the server and anyone else listening only see scrambled text. There is no way to join by typing a code.
- The server can still see that a game exists, when messages are sent and roughly how big they are.

## Hit photos
- When a shot hits in a game, the shooter's phone sends the player who was hit a small grainy black and white picture of what it saw at that moment (288 px wide, about 9 KB, with the hit zone and crosshair drawn on). It appears in that player's feed only, scrambled like every other message, and also beside the red HIT! (or OUT!) screen while that's showing.
- It's taken at the press of Fire but only sent once the target's phone has confirmed the hit. It's kept in memory in the feed and is gone when the next game starts or the player leaves; nothing is saved to the phone.

## Full screen
- The game asks the browser for full screen when you start or join a game or practise. Chrome leaves full screen whenever it asks a permission question (camera, location), so the game asks again on your next tap or trigger press.
- For no browser bars at all, add the game to the home screen (Chrome's ⋮ menu: "Add to home screen" or "Install app"; on iPhone: Share, "Add to Home Screen") and start it from its icon. `manifest.webmanifest` and `icons/` make it open full screen.

## Buttons and the map
- A strip of buttons sits between the camera view and the right-hand panel: Chat, Map and Feed. Chat shows messages (below). Feed shows the usual panel under the Fire button and ammo; Map shows the map there instead. Leave game and End the game now are in the Feed view.
- Phones ask for their location in the lobby. During a game each phone sends its GPS position every 3 seconds and every time it fires, scrambled like everything else.
- Team vs team: you see yourself and your team in your team's colour, with a see-through skull over anyone who is out (they still show, so teammates can see them heading for a respawn point). An opponent appears where they were when they fired, in their team colour, solid for 5 seconds and fading away over the next 5.
- Free for all: you see yourself (yellow); anyone else appears the same way when they fire (red, with a dashed border).
- The map is north-up and zooms itself to fit every player's position, including players it isn't showing, so the zoom hints at where opponents might be. It shows at least 30 m x 30 m and at most 1 km x 1 km around you (anything further away is ignored). It can't be dragged or pinched.
- Every marker with a known direction has a see-through cone showing which way that phone's camera is pointing (from the phone's compass: Android Chrome's absolute orientation, or the iPhone compass heading). Your own, your teammates' (with their positions), and opponents' at the moment they fired. Directions go out with each position, every 3 seconds, so other players' cones can be up to 3 seconds behind. A phone pointing almost straight up or down keeps its last direction. Compasses can be thrown off by metal and magnets nearby.
- Every phone receives every position (it only shows the ones above), so a determined player could dig opponents' positions out of their phone.

## Messages (the Chat button)
- During a game, Chat swaps the panel under the Fire button for two tabs: Compose and Read.
- In practice there are three pretend teammates on Red (Ava, Ben and Cal, on the first three band numbers that aren't yours) to message. Nothing is really sent: messages go in your own Read list and the feed. "Genuinely hurt" pauses your gun and you restart it as the host.
- Compose: pick who it's for (My team, or tick players on your team; Everyone is only for "I'm genuinely hurt"), press Next, then pick a message. You can only message your own team; the only message that goes to everyone is "I'm genuinely hurt", which always does. Free for all has no teams, so there it's the only message.
  - Actually I'm genuinely hurt, pause game: then Send. Goes with your location.
  - Reinforce me!: then Send. Goes with your location.
  - Move here, Defend here, Attack here: a map opens (drag and pinch to look around); tap the place you mean, then Send. Goes with your location and the place.
- A red dot on the Chat button counts unread messages. A banner on the camera view shows each new one for 5 seconds; "genuinely hurt" stays up in red until tapped. Tapping a banner opens Read.
- Read lists the game's messages, newest first, each with a small map: the sender's number where they were, the place they picked (if any, joined by a dashed line), and you. Your own sent messages are there too. Opening Read marks everything read; new ones carry a NEW tag.
- Answering: every received message (except the host's restart) has Acknowledge and Decline buttons; you can change your mind. An acknowledged message shows on your Map view: the place picked (MOVE, DEFEND or ATTACK, with the sender's number and a dashed line from where they were), or for "Reinforce me!" and "genuinely hurt", where the sender was (REINFORCE or HURT). A declined one doesn't. It stays on your map, however many messages come later, until you decline it or the sender cancels it (or the next game starts). The map also zooms to include acknowledged places.
- The sender's map shows their own message's place (labelled "yours ✓2" with how many acknowledged) as long as at least one player has acknowledged it.
- The sender can cancel their own message ("Cancel this message" under its status list). It comes off everyone's map; players who had it on their map get a banner saying so, and their copy is crossed out with no buttons. Cancelling "genuinely hurt" doesn't end the pause: only the host's restart does.
- The sender's copy in Read lists every player it was sent to with their status: Not delivered yet, Delivered, Acknowledged or Declined, and a count of each. In practice the pretend teammates get the message, then most acknowledge and some decline, a few seconds later.
- Messages are scrambled like everything else. Every phone in the game receives every message and only shows the ones meant for it, so a determined player could dig the other team's messages out of their phone. Messages are kept in memory only and are cleared when the next game starts.

## Pausing when someone is hurt
- Sending "Actually I'm genuinely hurt, pause game" (which always goes to everyone) pauses the game for everyone: every Fire button says PAUSED and nothing fires, reloads or scans, and shots already on their way don't count.
- Every phone shows GAME PAUSED over the camera view, naming who is hurt and saying that only the host can restart the game, by sending a restart message.
- Only the host can restart. The host's notice has a "Send the restart message" button; the host can also go to Chat, Compose, pick anyone, Next, and pick "Restart the game" (only the host sees it, and only while paused). It always goes to everyone. When it arrives, guns work again and everyone sees "(host) restarted the game".
- The host's phone also records the pause in the game set-up, so a phone that reloads or misses the message still pauses. If the host's phone is off line, the game stays paused until it's back.

## Game rules so far
- Lobby: after starting or joining a game, everyone waits in the lobby, which lists each player's band number and name. Whoever pressed "Start a new game" is the host.
- The host picks a game type, sets the kills needed to win and a game length (No time limit, or 2 minutes to 1 hour; 10 minutes by default), and presses "Start the game". Every hit that costs a life counts as a kill.
- The game ends when someone reaches the kills or when the time runs out, whichever comes first. When time runs out, the most kills wins (a draw if level), and the results say "Time ran out". During the game the time left shows faintly in the top-left corner of the camera view; it turns red for the last minute, with a "One minute left!" line in the feed and beeps for the last 10 seconds. While the game is paused (someone genuinely hurt) the clock stops, showing ⏸, and carries on from there after the restart. The host's phone keeps the time and ends the game.
  - Team vs team: the host puts each player on Red or Blue. The first team to reach the kills wins. Shooting someone on your own team doesn't count, and brings up a "You shot your friend! Are you really their friend?" warning.
  - Free for all: the first player to reach the kills wins.
- The host's phone keeps the score, so every phone shows the same one. The host can also end a game early.
- When the game ends, every phone shows the scores and how many times you hit, and were hit by, each player. "Back to the lobby" gets ready for the next game.
- Everyone starts with 3 lives. A hit costs a life, and the player who was hit is safe for 3 seconds. While safe they can't be hit, and they can't shoot either.
- With no lives left you're out: your Fire button only scans QR codes.
- Guns: settings for each gun (ammo, reload time, time between shots, hit-zone size, sound) sit in GUNS near the top of the game code. The first gun, the Blaster, has 6 rounds, a 5-second reload and 1 second between shots. After each shot the Fire button fills from left to right, like the reload, until it can fire again.
- Reload: point the camera at the floor and hold the button for the reload time. When out of ammo, holding the button while not pointing down shows a "Point at the floor" warning; lifting the phone mid-reload shows it again and restarts the count. Letting go cancels. On phones with no tilt sensor, just hold the button. With rounds left and the phone pointing down, a quick tap (under 0.3 s) still shoots, for players low down; holding tops up.
- The game screen works either way up. Held sideways: camera on the left, the Chat/Map/Feed buttons in a column, the panel on the right. Held upright: camera on top, the panel under it, then ammo, lives and Fire, with the Chat/Map/Feed buttons in a row along the bottom, so Fire is under the thumbs. It turns when the phone turns (where the phone's rotation lock is off), so the phone's own rotation lock can hold it one way, for example in a toy-gun mount. The lobby and results stay upright. The hit zone goes the way the screen is held.
- Camera zoom: pinch the camera view with two fingers (spread to zoom in, pinch to zoom out); the zoom level shows briefly on the picture, and the Zoom slider in the Feed panel follows. It's the camera's own zoom, so it only works where the browser allows a page to zoom the camera (mostly Android Chrome); elsewhere a pinch says "This camera can't zoom". Pinching the camera view never zooms the page.
- QR pick-ups: the codes the game reacts to are listed in the "QR code register" in the design doc. Refill cards give the scanner all 3 lives back. They're numbered, `PT:REFILL-LIVES-1` to `PT:REFILL-LIVES-9` (printable: `print/QR pick-ups - Refill points 1-9.pdf`, made by `print/make_refill_cards.py`; the old unnumbered `PT:REFILL-LIVES` card still works).
  - Scanning a refill card puts it on everyone's map as a green heart with its number, where the scanner's phone is (GPS). Scanning the same card somewhere else moves its point rather than adding another. With no GPS, the refill still works but the map isn't changed.
  - The points are kept by the message server, so players who join or reload get them, and they stay for later games with the same join QR code. Leaving forgets them. In practice, a scan shows only on your own map.
- Practice mode has an eye-test chart setting that turns one photo of the chart into a reading range for 50 mm and 80 mm bands.
