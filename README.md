# Super Awesome Cricket

A batting-only cricket game for phones, which also plays on a computer. It is one HTML page with no build step or game library.

Swipe as the ball reaches you:

- **Direction** aims the shot: up is straight, down is behind you, and left or right is square. Right is the off side for a right-hander and the leg side for a left-hander.
- **Flick speed** sets loft and power. A quick flick goes in the air and a slower swipe stays on the ground.
- **Length** decides the shot. Hit short balls left, right or behind you, and drive full balls straight.

Driving a short ball is risky. There is a 40% chance that it hits the batter on the head, or 30% if the timing is good (perfect, or only a touch early or late: within 0.09 seconds). After a hit on the head there is a 15% chance that the ball rolls onto the stumps and bowls them. That makes about one well-timed short drive in 22, and one in 17 otherwise. The numbers are in `HEAD` in index.html. Old challenge links leave it out.

A perfectly timed shot can't be caught behind, as long as it suits the length and isn't hit against the line of the ball (`sure` in `strike`). Just outside perfect the chance of a nick is about 1 in 100. It climbs smoothly as the timing gets worse (`CHIP`), and faster when he almost misses, up to about 1 in 4 (`bad` in `NICKS`, worked out in `edgeOdds`). Old challenge links leave this out.

Tap to block. A block rarely scores but is the safest way to keep your wicket. A perfectly timed one can't be caught behind either, even off a yorker. It uses the same perfect band as a shot, except that a fresh batter's isn't narrower. Old challenge links leave this out too.

Tapping to a short ball ducks under it instead (`ducks`, with the pose in `DUCK` and its timing in `DIP`). It is always safe and never scores. A short ball that keeps low on a worn pitch is still blocked with the bat. Old challenge links block as they always did.

Do nothing to leave the ball. Once it is too late to play a shot, the batter lifts the bat out of the way (`LEFT`, timed by `LEAVE`), and steps inside a ball that is close to him. He is bowled if it was hitting the stumps. A leave or a duck counts towards getting your eye in just as a block does.

Each batter gets their eye in by spending time at the crease. Every ball survived counts, including blocks, leaves and singles, and well timed shots, fours and sixes add extra. The bar at the top left shows how set they are, and the batter's name changes colour there and in the score (`SETTLED`):

- **Fresh** (green): the first few balls. The timing windows for a swing are 20% narrower, but not for a block, so it pays to play safe. Every ball survived counts in full here, even a miss, so it lasts eight balls at most. Batters get through it in five and all-rounders in six, or sooner with good shots.
- **Getting set** (yellow): timing gets easier with every ball. A batter who gets this far can't go back to fresh.
- **Eye in** (orange): the bar is full and timing is at its easiest.
- **On fire** (red): see below.

Challenges show the stages but leave out the harder timing when fresh, so that links already sent play the same.

 A full bar makes the timing window 30% wider and the perfect timing window 50% wider. After the first few balls, a scrappy shot or a miss sets it back slightly, by less than one safe ball earns. A new batter starts from nothing. The numbers are in `EYE` in index.html.

Two boundaries in a row with your eye in set a batter on fire for his next six balls. Before his eye is in, two in a row have a 5% chance of getting it in straight away, including a 1% chance of setting him on fire too. Shots carry further, sixes land deeper and ground shots are quicker. The numbers are in `HOT`.

## Computers and controllers

On a window wider than it is tall, and at least 480 pixels high, the game fills the whole window (`WIDE`) and the score, batters and bowler share one line along the top. The camera shows the same height as on a phone and more to each side. `UI` makes the panels and words bigger on tall windows. Phones and upright tablets keep the original layout. The same rule is in the style sheet and in `wideQ`, so change both together.

A controller such as a DualShock works through the browser's Gamepad API (`padTick`). Flicking either stick out from the middle swings in that direction. The ball goes in the air, or along the ground with L1 held. The speed of the flick makes no difference. Cross blocks and starts the next over, triangle or square opens the scorecard after an over (or move to it with the left stick or d-pad and press Cross), and Options opens the menu. In menus the left stick or d-pad moves, Cross presses, Circle goes back and the right stick scrolls. One press moves one place, and holding it for about half a second starts it moving by itself (`padWalk`). If a controller shows up twice, as it can with Steam running, only one copy is used (`pads`). Unplugging it pauses the game. Browsers only show a controller to the page after one of its buttons is pressed, and only allow full screen and sound after a click, tap or key press.

On a keyboard, the arrow keys swing, Shift keeps the ball down and space blocks.

## Levels

Easy, Medium and Hard. Medium is halfway between the other two on everything, so change it when one of them changes. It has a narrower band for perfect timing than Easy (`fine` in `DIFFS`), which also makes sixes harder, and a whole timing window (`ease`) 8% smaller, for blocks as well as shots. Hard narrows both again, with a window 16% smaller than Easy's. The bowling is 8% faster on Medium than on Easy, and 16% faster on Hard (`speed`). The computer's batting is the same on all three. Old challenges keep the speed they were sent with, and Medium ones the timing window too (`was`).

On Medium and Hard the bowlers bowl to their field (`plan`, `planned`). The fielders outside the circle decide it: with them square there are two or three short balls an over instead of the usual one every other over, and with them straight there are more full ones. A field packed on one side brings more balls on that side. It only changes the odds, so any ball can still turn up.

In the power play of a 20 over match or a shorter live match, about three overs in four start with both boundary fielders straight, on every level, and on Medium and Hard the bowlers lean towards full balls whatever the field. The fields and numbers are in `OPENING`.

Hitting a ball from outside off stump to the leg side can go wrong even with good timing, and more often with bad timing. The batter misses it, or gets a leading edge that goes up on the off side. The chance is `cross` in `DIFFS`: small on Easy, bigger on Medium and biggest on Hard. It grows with how wide the ball is and how far round the shot goes (`across`), and short balls are safer to pull. The other numbers are in `CROSS`. The nets leave out bowling to a field, as there isn't one, and old challenges leave out both.

The levels have moved along one twice, so the first two entries in `DIFFS` are older, easier levels that can't be picked now. They stay so that old matches and challenge links keep working, so don't remove them. A level that was already chosen keeps its name (`save.lv`).

A match keeps the level it began on. Changing the level during a match offers to start it again. Tournament matches and challenges are locked. From the nets the button changes the level for the nets and the next match (`save.diff`), and leaves any match already under way alone.

Easy shows the timing bar from the nets (`meter`), with the last ten swings of the innings. Its perfect band widens as the batter gets his eye in. In the nets, a circle also shows where the ball will reach the bat, and a ring closes onto it.

## Menu

The main menu (`menu`) has one button for each kind of game: a match, a series or tournament (`cupsPage`), a friend (`friendsPage`, online or offline) and the nets. **Carry on** comes first when there is something to go back to. Stopping an innings opens a short menu of its own (`pauseMenu`), with only what is useful in the middle of a match. Leaving the nets for the main menu ends them.

Setting up a match (`pickTeams`) is one screen for every format. Each choice is one line showing what was picked last time (`foldRow`), and a tap opens it. The format of a single match is kept in `save.mf` and the level in `save.diff`. The ground can be **Surprise me** (`save.gd` of -1), which never picks the last ground twice in a row (`anyGround`). The host of a live match gets the same lines in `showRoom`.

How to play shows when the game opens until **Don't show this again** is ticked (`save.noHow`). The level, sound, crowd, effects, full screen and How to play are on the Settings screen.

A voice says "over" when the scorecard comes up after an over (`sayOver`), as if over a radio, with a burst of static after it. There are three voices, two men and a woman. Two are picked at random for each match, one for each umpire, and they take alternate overs (`overVoice`, `M.ov`). They are short MP3s kept inside index.html in `OVER`, with their level. A small click plays for each bar as the other team's innings is played back (`click`, level in `CLICK`). Both follow the Sound setting.

## Stopping during a ball

Opening the menu, switching to another app, or closing or reloading the page can't undo a ball. Once it has been hit, missed or has reached the bat, it is played out at once and counts (`playOut`), and the menu says what happened. A ball that hasn't reached the bat, with no shot played, is bowled again on the way back. It is the same ball to the same field, because both come from numbers kept with the innings (`sd`, `same`). Nets are left out, as nothing counts there.

## Offline

`sw.js` saves the game on the phone at the first visit, so it opens without a connection after that. When there is a connection the newest page is always used. If a sound or icon changes, or a file is added, update `FILES` and raise the number in `NAME`. Live matches need a connection.

## Nets

Nets have their own venue (`netScene`) with only the batter and the bowler. The timing and the bowling are those of a 20 over match on the level chosen (`stg`), and the timing bar shows on every level, with that level's perfect band. Changing the level starts its marks and the counts again. There are no runs or wickets. After each ball the game says how early or late the swing was, and `meter` marks the last ten. The ball stops in the netting (`netBall`). The batter and bowler change every six balls.

## Grounds

There are ten, listed in `GROUNDS`. You pick one before each match, and it is kept in `M.gd`. Each rope is an oval, `a` metres out to the sides and `b` up and down the pitch around a point `c` metres from the batter. `rim` says how far out a point is, and `toRope` how far the rope is from the bat in any direction.

- **Himalaya Park**: a 70 metre circle below snowy mountains, inspired by the ground at Dharamshala in India. It took the place of the original City Ground, with the same rope and the same place in the list.
- **The Colosseum**: the biggest, with three decks of stands all the way round.
- **Cathedral Oval**: short to the sides and long straight, with a grass hill, a scoreboard and a cathedral at one end.
- **Windy Basin**: the smallest, a village ground with grass banks, a pavilion and houses on the hills.
- **Regent's**: about the size and shape of Lord's in London and loosely based on it, with an old brick pavilion at one end, a white media centre on legs at the other, and a slope.
- **Table Bay**: about the size of Newlands in Cape Town and loosely based on it. A flat-topped mountain with cloud spilling over it (`tableMountain`) stands above a grass bank with oaks and a white gabled clubhouse. At the other end are a tall stand, a train, painted houses and an old brewery. Its short boundaries make it a good ground for sixes.
- **Shalimar**: a nearly round ground loosely based on Lahore's stadium, with seats below a red-brick arcade and white domes and minarets behind. At the other end is a brick pavilion with a great arch.
- **Kolachi**: loosely based on the National Stadium in Karachi, and named after the city's old name. Green terraces between stands with white peaked canopies, below a flyover and the towers of the city. At the other end is a glass pavilion. It has the shortest boundaries to the sides.
- **The Ramparts**: loosely based on the ground at Galle in Sri Lanka. A grass bank and a road with tuk-tuks below the walls and clock tower of an old sea fort, with the sea on both sides. At the other end are a white pavilion with tiled roofs, the town, and a white pagoda on a hill. It has the shortest straight boundary.
- **Port Royal**: loosely based on Sabina Park in Kingston, Jamaica, and named after the old town across the harbour. Misty blue mountains above a long white-roofed stand and a party deck with speakers and striped awnings. At the other end is a tall concrete grandstand, with the harbour, its cranes and a container ship on both sides. The members' pavilion, square of the pitch, is only seen from above.

A metre or two on the rope changes the number of sixes a lot, because the best normal hit carries 78 metres. `four` and `six` change how often the computer hits them, so its totals suit the ground. The fields are written for Himalaya Park, and `fitField` moves the outfielders with the rope. `LOOKS` draws each ground from the pitch and `stadium` draws it from above.

Play changes ends after every over, as in real cricket (`END`), so every second over is seen from the other end. Everything about a ball is measured from the batter, so the rope and the fields are the same from both ends, and only the surroundings change: `scene` draws the other end of the ground (`back` in `LOOKS`), and `fieldView` turns everything outside the rope half way round. The giant screen (`screen`) slides to a new picture before each ball: the game's own sign, then adverts for made-up businesses, listed in `ADS`. The fence there is a ring of LED boards (`leds` from the pitch, `ledRing` from above, words and colours in `LED`), which show one of the same businesses at a time, never the one on the screen, and change with it. From above, the words run along the top and bottom only. The sides have upright logos (`ledLogo`), so nothing is ever upside down. The other ends have a painted pavilion with tiers of curved roofs at Himalaya Park (`lodge`), a giant screen at the Colosseum, white sail roofs at Cathedral Oval, the old stand at Windy Basin a media centre at Regent's, a tall stand and a brewery at Table Bay, a brick pavilion at Shalimar, a glass pavilion at Kolachi, a white one at The Ramparts and the grandstand at Port Royal. Each innings starts from the first end, and nets have only one.

In a tournament each round has its own ground and time of day. The final is always at the Colosseum at night, and the other four rounds are at four of the other nine grounds, picked at random when the tournament starts (`cupTour`, kept in `cup.at`). Tournaments begun before that carry on at the grounds in `CUP_AT`. Challenges are always at Himalaya Park in daylight, and it must keep its size and stay first in the list, so that challenge links already sent play the same. Matches from before there was a choice are there too.

### The slope at Regent's

The field falls 2.5 metres from one side to the other (`SLOPE`, on for any ground with `slope`). In the first over it runs down to the batter's left, and after each change of ends it is the other way (`downhill`), so over a match it favours nobody.

- A ball on the grass picks up speed downhill, loses it uphill and bends down the slope. It rolls about 15% further straight down and 11% less straight up (`pull`). Shots in the air and blocks aren't changed.
- A ball moves down the slope off the pitch, by about 8 cm for a fast bowler and 11 for a spinner, more if it lands short and less if it is full (`lean`). With a right-hander on strike that is towards the stumps and the legs in the first over, and away in the second.

The boards and the grass at the far end are drawn on a tilt, the high side is lighter from above, and the game says which way it runs in the first over from each end. The computer's innings leave the slope out.

### Traffic

Windy Basin, Kolachi and The Ramparts each have a road round the outside (`ROADS`), and `traffic` draws what drives on it from above: cars at Windy Basin, painted trucks, buses and tuk-tuks on the flyover at Kolachi, and painted buses and tuk-tuks at The Ramparts. From the pitch, the hills and stands are in the way. You only catch a glimpse (`passing`) through a gap or two in the grass bank at Windy Basin and The Ramparts: `BANKS` says where the gaps are, and `bank` gives the top of the bank. The stands hide all of it at the other end of The Ramparts, and the wall of the flyover hides all of it at Kolachi. The corners of the pavilions at Kolachi and The Ramparts reach over the road. `roof` in `ROADS` says where, and the traffic goes underneath (`underRoof`). The motorbike never makes a catch there. Everything has headlights on when the floodlights are on. With Effects off it is all parked.

One motorbike rides among them (`BIKE`). When a six comes down on the road, he sometimes catches it one-handed. The roads aren't equally easy to reach, so each has its own `odds`, which make it happen about once in every 100 sixes at each ground. The game says **Pakistan motorbike catch!** and it still counts as six. `luck` decides it as the ball is hit. To try it out, open the game with `#bike` on the end of the address and every six at those three grounds goes to the motorbike.

### Sight screens

Every ground except Regent's (`none` in `SIGHT`) has one behind the bowler's arm at each end: white in Tests, and black in everything else, including old challenges. Nets have none. `sightScreen` draws it from the pitch, and the end of `stadium` from above, with the sizes in `SIGHT`. Each is one sheet with a faint weave and soft folds (`cloth`), and the seats right beside it are empty (`clear`). Most lie over a block of seats, where nobody sits. Where there is a grass bank instead (`wheels`) it stands on wheels: the first end at Cathedral Oval, Windy Basin, Table Bay and The Ramparts. `PALE` keeps the colour, and `venue` draws the ground again when it changes. Traffic glimpsed through a gap in a grass bank goes behind it (`hide`).

## Night games

`M.tod` is `day`, `night` (20 over matches) or `dn`, day into night (50 over matches and Tests). `darkness` gives the light at each over from 0 to 1, and `venue` redraws the ground when it changes, only between overs. A 50 over match reaches sunset at the end of the first innings, and the second innings is all at night. In a Test the sun goes down in the second session of each day, and the third is all at night. The floodlights come on at `LAMPS`. They are on four poles outside everything else at each ground, except at Windy Basin and The Ramparts, where they stand on the edge of the ground, inside the road: `mast` draws them from the pitch, and `poles` from above, `POLE` metres from the rope. Light changes how the game looks but not how it plays.

## Tournament

Eight teams play 20 over matches in two groups of four. The top two in each group go into the semi-finals. A win is worth 2 points and a tie 1, and net run rate splits teams level on points. A tied knockout goes to the side with the better group record. The difficulty is fixed when the draw is made. The other matches are simulated when you finish yours (`cupOn`). It is saved in `save.cup`, separately from the match being played, and trophies are counted in `save.cups`.

## Series

Three or five matches against one team, all 20 over, 50 over matches or Tests. You pick the opposition or leave it to **Surprise me**. `newSer` puts every ground in `GROUNDS` in a random order and works through it, so a new ground joins in by itself and none comes round again until all have been used. The time of day alternates through `TIMES`. The level, and a Test's length and pitch, are fixed when the series starts.

A tied or drawn match counts for neither side. Once a side can't be caught the series is won, and the matches left can be played or skipped (`serTally`). It is saved in `save.ser`, separately from the match being played and from the tournament, and `bookSer` adds each match as it ends. Series matches count in player stats.

## Player ability

Batters and keepers have a wider timing window than all-rounders, and bowlers a slightly narrower one. Batters also get their eye in soonest. The numbers are in `SKILL`, which the computer's batters use too. It counts in the nets too.

## Live matches

Two people play each other, each on their own phone. One hosts and gets a four-character code, and the other joins with it or with a link ending in `#join=CODE`. Both pick a team. The host picks the match (5, 20 or 50 overs, or a Quick or Full Test), level, ground and time of day. After the toss they take turns to bat, and the one who isn't batting sees the score and every ball (`watchLive`), or taps **Watch the batting** to see it played.

`MP` holds the connection and `MP.S` is the match, the same on both phones: the toss and a list of balls for each innings. `syncM` turns it into the match the rest of the game knows. Each phone sends the whole of `S` after every ball, and `liveMerge` settles any differences. Balls are sent as results, and only the latest ones keep their descriptions. Anything from another phone goes through `liveTidy`.

Watching is separate from the match itself, so it can't change a score. While the other player is watching (`see` in their ping), the batter's phone also sends each ball as it was played: `showSet`, `showBall` and `showOver`, about 2 KB a ball. `viewTidy` checks them, and `viewNext` and `viewStep` play them through the normal `step` and `draw` in a `G` with `view` set, a few seconds behind. A ball that goes missing is skipped, and the score is put right from `MP.S` at the next one. A phone with an older version doesn't send `can` in its ping, so the button isn't offered.

A live Test follows the same rules as one against the computer (`liveCore` puts it in the shape `result`, `target` and `limit` use). There are up to four innings, with declarations, sessions, a wearing pitch and a draw if time runs out. A batter who walks away in the last innings loses, so nobody can escape with a draw that way. **Save for later** puts a Test or 50 over match aside on both phones (`save.later`, up to four, for 30 days), and it carries on when both open it again from **Play a friend online**. Until then the batter can play on alone and the 2 minute clock doesn't run.

A batter who doesn't touch the screen for 2 minutes (`LIVE.away`) has the innings closed where it is, after a warning for the last minute. The other player still gets to bat, or wins if it was the chase. If the phones lose each other, the batter can carry on and it catches up later. After 2 minutes without contact the other player can go on without them, or keep waiting. A phone that drops out keeps trying, and a closed page can rejoin with **Resume live match**, for 2 hours in a short match and 30 days in a 50 over match or a Test (`LIVE.keep`). Leaving a match gives it to the other player.

The connection works as in Super Awesome Golf: the phones talk to each other directly over WebRTC (`peerLine`), and PeerJS's free public server introduces them (`broker`). The addresses are in `NET`. That service has no guarantee, and its relays may not be running, so some pairs of devices can't connect: behind a VPN or a strict firewall, or on the same Wi-Fi when the router keeps its devices apart. Moving one to mobile data gets round that last one. `blocked` words the advice, and knows it is the same network when both phones have the same public address. A guest keeps looking for 20 seconds when the host can't be found, and the messages say how far the connection got. Raise `VER` when the messages, teams, grounds or levels change, because two phones only play together if it matches.

A normal match in progress is put aside (`save.hold`) and comes back afterwards. Live matches don't count in player stats.

## Offline matches

**Play a friend**, then **Play a friend offline** (`showOffline`), has the same match types as online, 5, 20 or 50 overs and Quick or Full Tests (`LIVE.overs`), played in turns, so the two never need to be playing at once. One player sets it up, and picks both teams. After the toss, whoever bats first plays their innings and sends a link through the phone's share sheet. The friend opens it, sees the score and scorecard, bats, and sends a link back. If the friend wins the toss, the first link asks them to choose. A Test goes back and forth for up to four innings, with declarations, a wearing pitch and a draw if time runs out, as it does online. There is no server and the game sends no alerts of its own: the message carrying the link is the notification.

The link (`#turn=`) holds the whole match, so it opens on any phone (`packMail`, `unpackMail`). `mailCoder` is an arithmetic coder, which spends less room on likely things such as a dot ball, and `mailWalk` lists everything in a match in order, for writing and reading alike. After the address, a finished 20 over match is about 160 characters and a Full Test about 700. Raise `MAIL.v` if anything in either changes, and keep the old reader, as `oldMail` does for links from the first version. Adding a team or a ground at the end of its list is fine, but changing the order of teams, players or grounds breaks links already sent. Everything in a link goes through `liveTidy`, and only whole innings are accepted.

The message with the link gives the score and what happens next (`mailText`), because WhatsApp and texts can't hide a link under words. The card they show for a link comes from the `og:` lines at the top of index.html and `card.jpg`. It is the same for every match, as the part of a link after `#` never reaches the site. A link as short as a code, or a card with the score on it, would need a server to keep the matches.

It uses `MP` and the live match's `S`, with `mail` set and no connection. `mailFlow` draws every screen. Matches are kept in `save.mail`, up to 12, for 60 days after they were last touched, and an innings can be left part way through. An innings already on the phone is never replaced (`mailMerge`), so opening a link again doesn't give a second go. Nothing stops someone opening it in another browser. These matches don't count in player stats.

## Old challenges

Live matches replaced the 5 over challenge, where one player batted and sent a link holding their score and the seed for the balls. New ones can't be made, but links already sent still open, and a result can still be sent back. `pack` and `unpack` in index.html write and read the links.

A batter reaching 50, 100 and every 50 after that gets a short celebration.

So does a bowler who takes a hat-trick, three wickets in three balls (`streak`). The bowler holds the ball up to the crowd (`hatView`). The balls can be spread over two of the bowler's overs, but not over two innings. When the other team's innings is simulated, a hat-trick by one of your bowlers is named under the bars as it plays back.

## Players

Players are lit 3D bodies built from their pose each frame and drawn with WebGL2, with no libraries (`FIG` in `index.html`). Phones without WebGL2, or where it runs too slowly, get the older flat figures (`flat`).

Building the bodies is the slow part, so whatever never bends (a head, a bat) and anyone standing still is worked out once, kept, and then only moved into place (`rigid`, and `FIG.still` for the poses). Add anything new that changes a head's look to `looks`, or players will share it by mistake.

A shot runs through three poses from `shotPoses`: contact, then two of follow through. `swingPose` starts it from however he is standing. The bat always reaches the ball on time, and the feet and body follow within the times in `SWING`, so a very late swipe doesn't make him jump. He leans after a wide ball (`stretch`, `REACH`). Nothing moves before a swipe except the backlift, which is the same for every ball. Directions are blended with `turn3`, so the bat swings round, and `LOWER` brings it down in front of him and clear of his helmet.

The look is slightly cartoony: bigger heads, hands and shoes, flat shading and a dark outline. The sizes are in `TOON`.

Each player's skin, hair, beard and face shape are worked out from his name (`face`), so they never change. `STYLE` sets the ones that match a name. `mood` picks the expression. After a four, six, dropped catch or wicket, the batter's face pops up in the corner (`badge`).

The bowler has no cap on (`bare`). The keeper wears gloves and pads (`keep`). When he has to run after a ball along the ground he throws his right glove away first (`SHED`), and it lies on the grass until the next ball. There is no umpire.

## Teams

There are eight teams, listed at the top of `TEAMS` with their colours and squads of 13. You pick your team and the opposition before each match or challenge. Two players from each side sit out at random (`resting`), never the keeper or two batters, and always leaving five who can bowl. The 13th player in each squad is a batter who was added later. He is last in the list, so that player stats keep their places, and the number after his name says how many of the squad bat before him. Matches and challenge links from before then leave him out. In coloured kit, the fielding side changes shirts if the two teams look alike.

The first six names in `OPPS` are from before there were teams. They stay so that old matches and challenge links still work, so add new teams at the end of `TEAMS`.

Every team has a men's and a women's side, chosen under **Teams** when a match, tournament or live game is set up (`isW`, `league`, `like`). Nets use whichever was chosen last. The women's sides have the same names, colours and surnames, and the same batting order and bowling, so they play exactly the same. Their first names are in `WOMEN`, one for each place in the squad, starting with the same letter as the man's. They are the second eight in `TEAMS`, so a new team has to go in at the end of the men's list and get a line in `WOMEN`, and because that moves the women's numbers, saved women's matches, stats and trophies would need moving too. Women only play women. Player stats and trophies are kept separately.

The women wear the same kit as the men, long trousers included. `fem` in `face` and `FIG` gives them their own build, faces and hair, such as a ponytail or plait out of the back of the cap (`WSTYLE` for the Combs).

## Matches

Play a 20 over match, a 50 over match or a two-innings Test. You bat every ball of your innings. The other team's innings are simulated ball by ball, and it makes about the same total whether it bats first or chases (`AI`). Matches save after each ball.

The bowler changes every six balls. A short summary shows after each over (`overCard`): both batters, their partnership and the bowler who has just finished. It waits for a tap, and its **Full scorecard** button opens the whole match.

The full scorecard (`scoreTabs`) has a tab for each team, and a Test shows both innings of a team with the latest first. It also shows at the end of each innings, and at the end of the match under the result. `cardOf` gives the figures of any innings. They are kept in `card` on each innings when it ends. In a challenge the friend's figures are worked out from the link (`replay`), which doesn't say how anyone got out.

Fielders dive for balls up to 2 metres out of reach. The longer the dive, the less likely they are to catch or stop it.

Not every nick is caught (`nicked`). Off a shot, about 45 in 100 carry to the keeper, 20 bounce just short of him and 35 run away behind for whatever the fielders allow. Off a block it is 45, 35 and 20. The ones that run away are ordinary balls along the ground (`travel`), so the keeper can dive to stop them and they can go for four, but a nicked four doesn't count towards being on fire. The numbers are in `NICKS`. In the nets and old challenges every nick counts as caught, and old challenges keep their old chances.

A nick that carries, or falls just short, cuts to a slow-motion shot of the keeper from down the pitch, so you can't tell at first which it will be.

The bowler is still following through when the ball is hit, so for about the first second he can only stick out a hand, and most balls go past him. The numbers are in `BOWLER`.

After a block with no run, the bowler or keeper has a set pace to the ball. The numbers are in `JOG`.

On Hard, dropped catches are rare: about 2 in 100 for a fielder standing under the ball, up to 5 in 100 if he has to run, and 10 to 18 in 100 if he dives and gets a hand to it. Easy drops 15 in 100 standing or running and about 40 in 100 diving. Medium is halfway, at about 9 and 27 in 100. The keeper only ever drops a big dive, including one for a nick: 20 in 100 on Easy, 14 on Medium and 8 on Hard. The numbers are in `HOLD`, and `hold` in `DIFFS` has those that differ for a level. Old challenges keep the chances they were sent with.

A dropped catch is announced the moment it happens.

A ramp can go straight up for a catch if it is mistimed, or the ball isn't short. The numbers are in `SKY`.

A ball that lands on the boundary line or past it is a six (`LINE`). One that bounces inside it first is a four.

The batters run for fours, sixes and catches as well, at the pace they would if a fielder were about to pick the ball up there (`running`), so you can't tell from them whether the ball will reach the rope. The exception is a four beyond doubt, when they save their legs and stay where they are (`certain`): no fielder is anywhere near it and it has plenty of pace left at the rope. The numbers are in `SURE`. It is only drawn, and adds nothing to the score.

A six needs a hard swing and close to perfect timing. A six flies its full distance into the crowd. The distance comes from the timing and power of the hit, and is measured from the bat to where the ball lands (`sail`).

20 and 50 over matches have the real fielding restrictions. In a 20 over match only 2 fielders can be outside the circle for the first 6 overs, then 5. In a 50 over match it is 2 for the first 10 overs, 4 up to the 40th and 5 for the last 10. There are never more than 5 on the leg side, or 2 behind square there. The limits are in `LIMITS` and the fields in `SETS`. The computer's innings follow the same shape (`AI.pace`). Tests and challenges have no limit and still use `FIELDS`, so challenge links already sent play the same. The field map says **Power play** during the powerplay and nothing about the limits after it.

The circle is a half circle 30 yards from the stumps at each end, joined by straight lines (`ringPt`), and is painted on the grass by `paintRing`.

Fielders move to the areas where you keep scoring, but never within `GAP` metres of a teammate. While the ball is being chased, fielders outside the circle who are only helping stay `SPREAD` metres from each other and from whoever is fielding it (`room`). It changes only where they are drawn, not the result. No fielder can cross the rope (`inside`).

## Wickets, crowd and effects

These are only drawn, and change nothing about the play, except that a ball that bowls the batter stays on screen about half a second longer, and a catch that is celebrated up to about three seconds longer.

- **The wicket** (`stumps`, `smashed`): the stump that is hit is knocked out of the ground, the others are left leaning and the bails fly. In white ball matches they light up red. The ball carries on through (`throughBall`). One that rolls on off the helmet only tips the bails off.
- **The crowd** (`fan`, `crowdBuild`): four pictures of people swaying and four of them jumping, each only the strip of screen they are in, shown in turn over the ground. They are made one at a time before a ball, never during one. They jump for fours, sixes, wickets and milestones (`whoop`). The crowd sits still on a phone that is struggling (`FIG.quick`).
- **Each ball**: a puff of dust where it pitches (`dust`), a seam that turns (`sphere`), and a burst of light and a jolt of the camera for a perfect hit (`flash`, `jolt`, with its sizes in `KICK`).

With Effects off there is no dust, flash or jolt, the crowd sits still, and broken stumps are shown where they end up.

- **Throws** (`handling`, poses in `OVERARM` and `UNDERARM`): the fielder picks the ball up, winds up and throws. It is overarm from `THROW.over` metres or more and underarm from closer. The keeper always throws underarm, unless he has thrown a glove away, and then it is overarm (`overarm`). Anyone within `THROW.hold` metres of either set of stumps just keeps the ball (`holds`). It flies in one smooth curve from the hand to the stumps (`ballPos`). `gather` lets go a moment later than it used to and the ball travels a little faster, so it arrives at the same time and the runs are the same.
- **Catches** (`joyful`, `TOSS`, `MATES`): the catcher flings the ball up and away, and up to four nearby teammates run in to join him. Two join the keeper. It happens after every diving catch, and after a crucial one in a close game, going by the Win Predictor. After any other catch, or any at all once the match is nearly settled, it happens about one time in seven. What counts as close, settled and crucial is in `JOYFUL`. Before the Win Predictor starts, and in challenges, only diving catches are sure to get it. It is left out when Effects are off. In a live match the batter's phone decides, and sends it with the ball (`toss`).
- **The ball** (`sphere`): six rows of stitches up close, and one band from further off. It gets duller and more scuffed as the innings goes on (`ballAge`, `SCUFF`). It is drawn smaller from above than it used to be. The seam (`seamAxis`) stays upright for fast and swing bowlers and wobbles for spinners. It also wobbles once the ball has been hit or thrown, faster the quicker it is moving (`tumble`).

In a Test there is a new ball after every 80 overs of an innings, or 27 in a Quick Test (`fresh` in `BALL`). A new ball swings up to 20% more than usual and an old one 15% less, and spin turns 8% less with a new ball and 12% more with an old one (`aged`). A brand new ball also swings a touch for a fast bowler. This is only for balls you face in Tests. The computer's innings doesn't use it.

## Win Predictor

In the second half of a match a graph shows each side's chance of winning, and of a draw in a Test. It covers the chase in limited overs, and the third and fourth innings of a Test. It is on the summary after each over (`winOver`), under the bars while the computer's innings plays back, and in the commentary of a live match. Old challenges and nets leave it out.

`winModel` works backwards from the end of the match through every score it could reach, using the same numbers as `simInn`, so if the computer's batting changes there, check this still agrees. For a person it starts from the computer's average and moves towards their player stats in that format, or in a live match towards their own earlier innings (`winPast`). It then learns from each over of the innings. The numbers are in `WIN`.

In matches between two computer teams, sides given a 60% chance won about 60% of the time, to within about 5 points in limited overs. In Tests it is a little rougher, and draws come up slightly more often than it says. The chances are kept with each innings (`wp`), except in a live match, where each phone works them out from the balls.

## Test matches

Five days of three sessions, with 10 overs a session (Quick) or 30 (Full). The numbers are in `TEST`. `clock` works out the day and session, and `breakAt` finds lunch, tea and stumps. A part over at the end of an innings counts as a whole one, so breaks always fall between overs. Batters lose a fifth of their eye in over a break. If time runs out the match is drawn, and a computer team that can't reach its target in time blocks for the draw.

With the wearing pitch on, spin turns further from day 3 and the odd ball keeps low or jumps (`roughen`). The clay also gets paler and dustier. It makes the computer's batters easier to get out too.

### How the pitch looks

Cracks and bowlers' footmarks are only drawn, and change nothing about the play. `pitchLook` works both out after each over from how far the match has gone, with the numbers in `LOOK`, and `paintWear` draws them over the grass (`wearAbove` from above).

- **Cracks** (`CRACKS`) come only in Tests with the wearing pitch on. There are none for two days, a few on day 3 and the most on day 5.
- **Footmarks** (`TREAD`, `BARE`, `CRUMBS`) come in every match, at both ends: on the grass of the run up, on the creases and where the bowler follows through. They are faint by the end of a 20 over match, a little clearer by the end of a 50 over match, noticeable from day 2 of a Test and strongest at the end.

They belong to the ground, so they turn round with it when play changes ends. Nets and old challenges have neither. To try it out, open the game with `#day1` to `#day5` on the end of the address, and Tests look as they do at the end of that day.

## Player stats

One page for the person playing, whichever teams they pick (`statsPage`), with a tab for each format. Nets, challenges and live matches don't count.

- **Matches and shots** are kept by format in `save.me`: matches won, lost and level (`bookWin`, once for each match, including tournaments and series), what happened to each ball faced (`bookBall`: in the air, along the ground, blocked, left or ducked, or missed, listed in `SHOTS`; an edge behind counts as in the air), and the runs from each kind of shot. Series won are counted there too, and trophies are in `save.cups`. This began in late December 2026. The first time that version opens, it adds the matches in the saved tournament and series, and `old` marks a phone that had player stats before then, so the page can say that they go back further.
- **Players** come from career batting and bowling, kept for each team and format in `save.careers` and added when an innings ends. The page puts all the teams together. The other team's innings are simulated, and your bowlers get the figures on its scorecard. `save.stats` holds the original players from before there were teams. Best average needs `STATS.least` innings.

## Title screen and icon

The title screen (`#splash`) shows for about four seconds, or until it is tapped. The words land with a normal bat crack, the pistol and the shotgun, the crowd cheers as the ball flies in, then the picture zooms out. The sound times are in `TITLE` and have to match the animation times in the style sheet. Browsers block sound until a page is touched, so it says "Tap to start" first, unless sound is already allowed. With Sound or Effects off it plays silently straight away. `tools/make-icon.html` is the drawing the icons are made from.

## Files

- `index.html`: the whole game
- `manifest.webmanifest` and the icons: let the game open full screen from the home screen

The ball is red in Tests and nets, pink in Tests that run into the night, and white in everything else (`ballCol`).

Confetti, the title screen and other movement show on every phone, including ones set to remove animations. **Effects** in the menu turns them off (`still`).

In Test matches both sides wear whites. Caps and helmets keep a team colour.

Bat sounds are made in code: woody cracks for normal shots, a dull knock when mistimed, a tap for blocks, a pistol for a white fireball and a shotgun for a red one.

The tail behind a fireball (`comet`, with its numbers in `TAIL`) is drawn as whole shapes along one smooth curve, so it has no visible joins on a large screen. With effects off it keeps its shape but doesn't flicker.

Crowd sounds are in `crowd`, built by `tools/make-crowd.py` without any recordings: a looping murmur, looping applause and cheering that swell as a boundary or catch becomes likely, a lift when the ball is hit, applause for fours and cheers for sixes and wickets. `mood` in index.html decides how excited the crowd is.

## Copyright

Copyright (c) 2026 whitmatt-create. All rights reserved. The fonts and the speech model behind the "over" calls were made by others and keep their own licences. See [LICENSE](LICENSE).
