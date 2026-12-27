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
- A strip of buttons sits between the camera view and the right-hand panel: Chat, Map and Feed. Chat shows messages (below). Feed shows the usual panel under the Fire button and ammo; Map shows the map there instead. A fourth button, Leave, takes you out of the game after asking (for the host it warns that leaving ends the game for everyone). Leave game and End the game now are also at the bottom of the Feed view.
- Phones ask for their location in the lobby. During a game each phone sends its GPS position every 3 seconds and every time it fires, scrambled like everything else.
- Team vs team: you see yourself and your team in your team's colour, with a see-through skull over anyone who is out (they still show, so teammates can see them heading for a respawn point). An opponent appears where they were when they fired, in their team colour, solid for 5 seconds and fading away over the next 5.
- Free for all: you see yourself (yellow); anyone else appears the same way when they fire (red, with a dashed border).
- The map is north-up and zooms itself to fit every player's position, including players it isn't showing, so the zoom hints at where opponents might be. It shows at least 60 m x 60 m (as the message map does) and zooms no closer than zoom 19, the most detailed map tiles there are; closer than that, an open hill was one plain colour and looked blank. It shows at most 1 km x 1 km around you (anything further away is ignored), and can't be dragged or pinched. A scale bar shows distances.
- Player markers are 24 px circles (yours 29 px, with a black ring).
- Every marker with a known direction has a small black triangle just outside its circle, pointing the way that phone's camera is pointing (from the phone's compass: Android Chrome's absolute orientation, or the iPhone compass heading). Your own, your teammates' (with their positions), and opponents' at the moment they fired. Directions go out with each position, every 3 seconds, so other players' pointers can be up to 3 seconds behind. A phone pointing almost straight up or down keeps its last direction. Compasses can be thrown off by metal and magnets nearby.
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
- Waypoints off the map: when an acknowledged waypoint (or one of yours that someone acknowledged) is outside the map view, for example more than 500 m away so the map won't zoom out to it, a pointer sits on the edge of the map pointing towards it, in the message's colour, with its tag, the sender's number and the distance from you (e.g. "MOVE · 1 · 710 m"; from the middle of the map if your GPS isn't fresh). It goes when the waypoint comes into view, or when the message is declined or cancelled.
- The sender's map shows their own message's place (labelled "yours ✓2" with how many acknowledged) as long as at least one player has acknowledged it.
- The sender can cancel their own message ("Cancel this message" under its status list). It comes off everyone's map; players who had it on their map get a banner saying so, and their copy is crossed out with no buttons. Cancelling "genuinely hurt" doesn't end the pause: only the host's restart does.
- The sender's copy in Read lists every player it was sent to with their status: Not delivered yet, Delivered, Acknowledged or Declined, and a count of each. In practice the pretend teammates get the message, then most acknowledge and some decline, a few seconds later.
- Messages are scrambled like everything else. Every phone in the game receives every message and only shows the ones meant for it, so a determined player could dig the other team's messages out of their phone. Messages are kept in memory only and are cleared when the next game starts.

## Pausing when someone is hurt
- Sending "Actually I'm genuinely hurt, pause game" (which always goes to everyone) pauses the game for everyone: every Fire button says PAUSED and nothing fires, reloads or scans, and shots already on their way don't count.
- Every phone shows GAME PAUSED over the camera view, naming who is hurt and saying that only the host can restart the game, by sending a restart message.
- Only the host can restart. The host's notice has a "Send the restart message" button; the host can also go to Chat, Compose, pick anyone, Next, and pick "Restart the game" (only the host sees it, and only while paused). It always goes to everyone. When it arrives, guns work again and everyone sees "(host) restarted the game".
- The host's phone also records the pause in the game set-up, so a phone that reloads or misses the message still pauses. If the host's phone is off line, the game stays paused until it's back.

## Weak signal, leaving and coming back
- **Lobby buttons:** Reconnect and Leave game sit at the top of the lobby. Reconnect starts a fresh connection to the message server and asks the host's phone to send the game set-up again.
- **Joining:** when you press Join or Start, the phone keeps trying to reach the server however long it takes, with a Cancel button. After 12 s it suggests waiting, cancelling, or trying the other server.
- **No signal bar:** after 2 s without a connection, the camera view shows "No signal · trying again" (with how many messages are waiting to send), and the lobby shows a red note.
- **Players with no signal:** when the server drops a phone, or nothing has been heard from it for 40 s, it isn't removed. It stays on everyone's lists greyed out, with "no signal for N s", and an amber dot in the lobby (green when connected). The status line says e.g. "3 players here · 1 no signal". It's dropped after 2 minutes. Pressing Leave sends a "bye", which removes the player at once. When a phone comes back with a new connection, its old entry is replaced (no duplicate band).
- **Starting with someone missing:** players with no signal are still put in the game when the host presses Start, and go straight into it when their signal comes back.
- **Joining a game in progress:** anyone in the lobby while a game is on gets a "Join the game now" button. Their phone asks the host's phone (again every 5 s until it works); the host adds their band, on the smaller team in team vs team, with full lives. Every feed says e.g. "Teddy (band 4) joined the game on the Blue team."
- **Messages that wait:** hits, replies to hits, chat messages, acknowledgements and refill scans wait while there's no signal and are sent when it returns. Each is kept until the server confirms it; if that takes over 6 s, the phone starts a fresh connection and sends it again. Map positions are not kept (they'd be out of date). Receiving phones ignore repeats (a repeated hit gets the same answer, not a second life lost).
- **Late hits:** a hit counts only if it reaches the target within 15 s of the shot (phones' clocks agree to about a second). Later, the target's phone answers "late" and the shooter sees "Too late: that shot took too long to get through". The shooter's message says when there's no signal or the target's phone has none.
- **Dead connections:** every phone hears its own "still here" (every 15 s) back from the server. If nothing at all arrives for 35 s, or nothing comes back 8 s after a check, it starts a fresh connection. A check is made whenever the screen comes back on or the phone gets its signal back.
- **The score catches up:** each phone's "still here" record carries the hits that cost it a life in this game, by shooter. The host's phone takes the larger of that and its own count, so hits the host missed while it had no signal are counted when it hears that record. Replies to hits carry the same running total, so nothing counts twice. The host also re-sends the game set-up every 15 s, and a lobby phone that can't see the set-up or its team asks for it.
- **Coming back after a reload, or the browser closing the page:** while in an online game, the phone remembers which game it's in (`pt-active`) and its lives, ammo and kills for the current game (`pt-state`, both in localStorage, for up to 3 hours). Opening the game again goes straight back in as the same player, with the same lives and ammo ("Back in the game" in the feed). Leave forgets the game. A newer join link wins over the remembered game. Chat messages from before the reload aren't kept.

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
- The game screen works either way up. Held sideways: camera on the left, the Chat/Map/Feed buttons in a column, the panel on the right. Held upright: camera on top, then ammo, lives and Fire straight under it, then the panel (Feed, Map or Chat), with the Chat/Map/Feed/Leave buttons in a row along the bottom. It turns when the phone turns (where the phone's rotation lock is off), so the phone's own rotation lock can hold it one way, for example in a toy-gun mount. The lobby and results stay upright. The hit zone goes the way the screen is held.
- Camera zoom: pinch the camera view with two fingers (spread to zoom in, pinch to zoom out); the zoom level shows briefly on the picture, and the Zoom slider in the Feed panel follows. It's the camera's own zoom, so it only works where the browser allows a page to zoom the camera (mostly Android Chrome); elsewhere a pinch says "This camera can't zoom". Pinching the camera view never zooms the page.
- Freeze after firing: at Fire (a real shot, in games and practice) the camera picture stays still, dimmed, with CHECKING… at the top, for 1 second (the wait between shots), or until the shot has been read if that takes longer (at most 5 s). When the read is done, CHECKING… goes and a green box (purple for a teammate) is drawn round the band that was hit; the result shows at the bottom of the picture. The answer from the target's phone doesn't hold the picture up. `FREEZE_MS` in index.html sets the time; 0 turns it off.
- QR pick-ups: the codes the game reacts to are listed in the "QR code register" in the design doc. Refill cards give the scanner all 3 lives back. They're numbered, `PT:REFILL-LIVES-1` to `PT:REFILL-LIVES-9` (printable: `print/QR pick-ups - Refill points 1-9.pdf`, made by `print/make_refill_cards.py`; the old unnumbered `PT:REFILL-LIVES` card still works).
  - Scanning a refill card puts it on everyone's map as a green heart with its number, where the scanner's phone is (GPS). Scanning the same card somewhere else moves its point rather than adding another. With no GPS, the refill still works but the map isn't changed.
  - The points are kept by the message server, so players who join or reload get them, and they stay for later games with the same join QR code. Leaving forgets them. In practice, a scan shows only on your own map.
- Practice mode has an eye-test chart setting that turns one photo of the chart into a reading range for 50 mm and 80 mm bands.

## Reading the codes and T-shirts
- A firm read needs 8 or more agreeing scan lines, twice as many as any rival code at the same spot, stripes at least 1.6 px, and the stripes running sideways for at least 1.3× the code's height. Two exceptions: 0.6× with 30+ lines (a band seen close up or cut off by the edge of the picture), and since build 20261226-1830, 0.75× with 16+ lines, for the full-height T-shirt code. It doesn't go lower because a garden fence in Alec's test photos measures 0.67 with 15 lines.
- Printable T-shirt codes are in print/, made by `print/make_shirt_codes.py`:
  - Landscape: one code per A4 landscape page (281 × 184 mm).
  - Portrait: one code per A4 portrait page (200 × 224 mm, stripe unit 14 mm), with the player number underneath.
  - Each comes as one PDF with all 18 players, 18 separate PDFs, and 300 dpi JPGs.
