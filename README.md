# Schmoop Quest

A retro pixel-art browser game (Stardew Valley-style art). Pick your Staffy and explore nine places, from the park and veggie garden to the house, garage and vet, snapping up snacks before it's home time.

## How to play

**Play online:** https://bushy13.github.io/schmoop-quest/ (computers, phones and tablets). Or double-click `index.html` to play from this folder: no install or internet connection needed. The **How to Play** option on the title screen explains everything in-game, with pictures.

| Key | Action |
| --- | --- |
| Arrow keys | Move (also navigates menus) |
| A (hold) | Sneak: creep along slowly and quietly. Critters don't notice you until you're close, pet store staff spot you from less far, and at night it's the quiet way to move |
| S | Bark: scares off birds and ducks, makes awake cats back off for a while, and a second bark while they're still wary sends them running off to somewhere else on the map (it wakes sleeping ones), and it's noisy. At night outdoors, hold S to howl at the moon |
| D (hold) | Run (uses stamina, shown as the RUN bar in the round panel). Shift also works |
| Space | Sniff: every snack within about 7.5 tiles (about 5 metres) glows (rare ones in rainbow colours), with arrows at the screen edge for off-screen ones |
| W (hold) | Beg, in the Beg levels only (W does nothing anywhere else) |
| Esc / P | Pause menu: Resume, Restart Level, This Game (the pop-up for the kind of game you're playing), How to Play, Options, Quit to Menu |
| M | Mute everything |
| N | Music on/off |
| Enter | Choose a menu option |

**On a phone or tablet** (turn it sideways; held upright it asks you to): the game fills the whole screen, and on a phone the playing field zooms in (up to 1.5×) so the dog, snacks and HUD are big enough to read; menus stay full size. Put your right thumb down anywhere on the right half of the screen and slide to move (a joystick appears under it). Small see-through round buttons sit bottom-left, over the game: **SNIFF** (top, glows when ready), **RUN** (nearest the edge), **SNEAK**, **BARK**, plus **BEG** in the Beg levels. Hold them like the keys. **Options → JOYSTICK** swaps the sides, and **PHONE ZOOM** turns the zoom off (both only show on a touch screen). **II** in the top corner pauses; on menus it becomes **✕** (back / no). Tap menu items, tabs and level tiles. On Choose Your Dog, tap the dog, tap either side of the difficulty or level row to change it, then **START!** In tug of war and the snake fight, two big ◀ ▶ pads fill the bottom: tap them in turn. All the hints and How to Play name the buttons instead of keys (pressing a real key switches back). For full screen: on iPhone/iPad use Share → **Add to Home Screen** (opens like an app, with a Harley icon; Apple doesn't allow full screen in a browser tab, in Safari or Chrome, so the title screen shows this tip there); Android goes full screen on the first tap. Progress is saved per device and browser. `js/touch.js` builds these controls: each one just sends the matching key press.

**Title screen:** **Continue Schmoop Quest** (once you've made progress) jumps straight into your furthest level with your last dog and difficulty (or the level picker once you've finished). **Begin New Schmoop Quest** starts again from level 1: after a "START OVER?" check it wipes your stars, unlocked levels, best scores and the pop-ups you've seen, but keeps your options. **Bedtime Story** appears once you've finished the game. **Options** has music and sound volume, screen shake on/off, **reduced motion** (no shake, freeze-frames, slow-motion or screen wipes), and on a touch screen **joystick** side and **phone zoom**. Settings are saved.

**Game cards:** every level starts with a card for its kind of game (Snack Hunt, Menace Run, Fetch, Beg, Bird Chase, Lizard Boop, Kitchen): **THE GAME** (what to do, in a sentence or two) and **CONTROLS** (the keys), with your dog doing the game's move (in its raincoat if it's raining). Replay Level and Restart Level skip it. The Tug of War and Snake Fight mini-games show theirs only the first time. The first time you meet a game, the card is a big moment: it bounces in, "NEW GAME!" flashes, the name slams in letter by letter, and confetti and hearts burst out with a fanfare (LET'S GO! after a second and a half). After that it's a calm "HOW TO PLAY" reminder. Press Enter for LET'S GO!

**How to Play** opens on **Controls**: every key drawn as a key cap, with your dog acting it out. The other tabs (two rows of four): The Goal, Snacks, Your Dog, Dangers, Distractions, Places & Weather and Mischief, each a short page. The special levels explain themselves with a pop-up the first time you play each one. Up/down swaps rows.

**Choose Your Dog** screen: up/down picks a row (dog, difficulty, level); left/right changes it. Enter (or clicking a dog's card) picks that dog and drops you down to Difficulty; Enter on Difficulty or Level starts. Each card shows the dog's name and trait.

**Locked dogs:** Bobbin and Dashy start locked (greyed out, with a padlock and "FINISH 10 LEVELS" / "FINISH 20 LEVELS"). Beat level 10 and Bobbin joins; beat level 20 and Dashy does. A "NEW DOG UNLOCKED!" card shows once for each: the padlock pops off and colour sweeps across their card. Saves already past those levels unlock them straight away (the card shows on the title screen). Begin New Schmoop Quest locks them again.

**Choose Level** (from the title screen): six pages of tiles (all 50 levels, plus the Bedtime Story), with your total stars at the top, each with a snapshot of the level, your best stars, and a padlock on levels you haven't unlocked yet. Each level number always builds the same layout, so the snapshot matches what you play, but the snacks, critters and cats are placed somewhere new every time you play it. Tiles also show your best round score for that level.

**The HUD:** the round panel (bottom-left; top-left on phones, out of the way of your thumb) has the big snack counter (e.g. `3 / 11`, "8 TO GO"), your score, the **combo** meter, and the RUN, SNIFF and SNEAK keys. Each snack you eat flies into the counter. The timer is at the top in the middle; level info and the menu keys are small along the top. The HUD hides behind the pause menu and results.

### The dogs
- **Harley** (black Staffy, white chest, green collar) is **Anxious**.
  - He sees danger coming: warning bubbles over nearby cats, critters, birds and bees.
  - Cats make him shiver at half speed for 3 seconds, and birds make him nervous (70% speed, 2 seconds).
- **Bobbin** (white Staffy, pink nose, pink collar, tongue out) is **Deaf**.
  - She never slows down near danger.
  - She gets no warnings, and she chases birds.
- **Merlin** (Maremma, big and white) is a **Gentle Giant**.
  - Rain never slows him, so he needs no raincoat.
  - He's the biggest dog, just over a tile across. He can't squeeze through 1-tile gaps (a little "TOO BIG TO FIT!" bubble over his head; once per level in Menace Run). His size counts when he smashes, grabs and boops, so he reaches things with any part of himself. When you play as him, snacks (and Fetch throws) only go where a dog his size can reach.
- **Bean** (blonde Irish Wolfhound x Lab, a bit bigger than Harley) is a **Guardian**.
  - His bark is louder: it sends cats and birds packing from 1.5× as far.
  - He's easily distracted, and chases things for 1 second longer.
- **Whiskey** (silver-cream Wolfhound x Lab with a grey muzzle and ears, Harley's size) is a **Puppy!**
  - Her run bar lasts 2 seconds longer, and people who'd say no in the Beg levels sometimes give in (10%).
  - She chases things for 2 seconds longer.
- **Sparkles** (grey Chinese Crested, a bit smaller) is **Not Too Fussed**.
  - Distractions only get him half the time. Otherwise it's "MEH." and he ignores that one for a few seconds.
  - An old hip injury: his run bar runs out 1 second sooner.
- **Dashy** (very fluffy grey and white Klee Kai, a bit smaller) is **Your Queen!**
  - Cats keep their distance and never swipe her, and she ignores critters, birds and moths (toys and the TV still get her). Rain never slows her.
  - She's getting on, so her run and zoomies are 30% slower. She takes small, quick steps.

"Distractions" means chases and fixations (toys, the TV). Choose Your Dog shows three dogs at a time: use the arrows to scroll. The tug-of-war and rival dog is a random one of the others each level.

**Owners:** each dog has its own owner, who comes to take it home, cooks in the Kitchen, throws for Fetch and sleeps in the bed: Harley and Bobbin's is blonde in denim overalls; Merlin's has red hair and a purple dress; Whiskey's has black hair, glasses, a light blue shirt, khaki cargo pants and white trainers; Bean and Dashy's has grey-blonde hair and a green dress; Sparkles' has short grey hair and a black dress.

### Difficulty
| | Easy | Medium | Hard |
|---|---|---|---|
| Snacks | More | Normal | Fewer |
| Cats | Fewer, never follow you | Normal, follow when close | Twice as many, hunt you from far away |
| Distractions | Fewer | Normal | More |

The table is for the snack hunts. On Choose Your Dog, the line under DIFFICULTY says what it changes in the game the chosen level is (Menace Run, Fetch, Beg, Bird Chase, Lizard Boop or Kitchen each have their own).

### The 50 levels
Every place comes in variants: **outdoors** (Park, Veggie Garden, Pool Yard, Dog Park, Beach, Market) can be sunny, rainy or night; **indoors** (House, Garage, Vet, Pet Store) can be day or night. There are **50 levels** in five sections of ten: 15 snack hunts (12 places and variants, plus three harder "II" remixes), and 35 special levels: 8 Menace Runs, 6 Fetch, 6 Beg, 5 Bird Chase, 5 Lizard Boop and 5 Kitchen. There are never more than two snack hunts in a row, and never the same kind of special level twice in a row. Each place shows up in daylight before its rainy and night versions, and the levels get busier as you go. (Saves from before Bird Chase, Lizard Boop and Kitchen came in keep their stars on the levels that stayed; the 15 snack hunts they replaced are gone.)

1 Park · 2 Veggie Garden · **3 Bird Chase: Park** · 4 House · **5 Menace Run: Park** · 6 Pool Yard · **7 Lizard Boop: Veggie Garden** · **8 Kitchen: Breakfast** · **9 The Market (beg)** · 10 Dog Park
**11 Fetch: Park** · 12 Garage · **13 Bird Chase: Beach** · 14 Beach · **15 Menace Run: Veggie Garden** · **16 Lizard Boop: Pool Yard** · 17 Vet · **18 Kitchen: Lunch** · **19 Fetch: Beach** · 20 Rainy Park
**21 The Family Party (beg)** · **22 Menace Run: Pool Yard** · 23 Pet Store · **24 Bird Chase: Dog Park** · **25 Fetch: Dog Park** · 26 House at Night · **27 Lizard Boop: Veggie Garden II** · **28 Menace Run: Beach** · **29 Kitchen: Dinner** · **30 The Rainy Market (beg)**
31 Garage at Night · **32 Bird Chase: Rainy Park** · **33 Fetch: Rainy Beach** · 34 Park II · **35 Menace Run: Rainy Pool Yard** · **36 Lizard Boop: Pool Yard II** · **37 The Party at Night (beg)** · **38 Kitchen: Sunday Roast** · **39 Menace Run: Dog Park** · **40 Fetch: Rainy Park**
41 Beach II · **42 Bird Chase: Beach at Night** · **43 The Night Market (beg)** · **44 Lizard Boop: Veggie Garden at Night** · **45 Menace Run: Rainy Park** · **46 Kitchen: Midnight Snack** · 47 Dog Park II · **48 Fetch: Park at Night** · **49 Market II (beg)** · **50 Menace Run: Dog Park at Night**

**The ending:** finish level 50 and pick **THE END: TIME FOR BED** for a bedtime story: your dog trots in, curls up in its bed by the fire and falls fast asleep ("SCHMOOP QUEST COMPLETE! WHAT A BIG DAY I'VE HAD. I CAN'T WAIT TO DO IT ALL OVER AGAIN TOMORROW."), with your total stars out of 150. After that, the title screen's **Bedtime Story** and the last tile in Choose Level play it again.

(Saved progress from older versions moves across automatically: each level's stars go to the matching level, repeats of the same place keep their best, and progress past the end unlocks all 50. The ordinary places keep the same map layouts they had before.)

### Special levels
- **Menace Run** (Park, Veggie Garden, Pool Yard, Beach, Dog Park, some rainy or at night): 30 seconds of zoomies that never run out, on a map stuffed with 40-90 things to smash (bins, wheelie bins, cones, pot plants, gnomes, boxes, garden chairs...). Every crash scores, with the combo; run into a stick or a shoe and your dog grabs it and shakes it about. It's a race: the other dog (Bobbin if you're Harley, Harley if you're Bobbin) is smashing things too, and at the Dog Park every dog is a menace. Stars: 10 / 18 / 28 crashes, or 3 stars for finishing first with 18+. Fast music (176 BPM, faster in the last 5 seconds).
- **Fetch** (Park, Beach, Dog Park, some rainy or at night): the owner asks "DO YOU WANT THE BALL?", spins round three times and flings it: it can land anywhere you can get to (sometimes in a bush). You see which way it goes. If it lands on screen you see it land; if it flies off screen, an arrow shows its direction only while it's in the air, and then you have to go that way and find it (sniff to show it). You race **1 other dog on Easy, 2 on Medium, 3 on Hard** (picked at random from the other dogs). Nobody can move until everybody can: every dog sets off together a moment after the throw ("GO!"). They only saw the direction too, and guess how far (better guesses on Hard). Grab it and bring it back to her. Bump into whoever's carrying it to steal it. 5 throws, 30 seconds each. Stars: 1 / 3 / 4+ balls. At the **Dog Park** every dog chases the ball: any of them can grab it or steal it, a park dog that gets it runs off and drops it after a few seconds, and the results name the **ball hog**.
- **Beg** (The Market, rainy and at night, Market II, The Family Party and The Party at Night): hold **W** next to someone and your dog sits, then begs on its back legs while a cute meter fills. Some say "OH LOOK HOW CUTE YOU ARE! HERE YOU GO!" and drop a snack; others say "NO WAY, THIS IS MY PIZZA!" (whatever they're eating), and plenty can't make up their mind ("HMM... MAYBE LATER?", a ? over their head): ask them again a few seconds later and they decide. Otherwise each person can be begged once (a Y or X over their head). Get 10 snacks before time runs out (100 / 90 / 75 seconds). Now and then someone leaves a plate on a table: sneak up and pinch it (it counts!), but if anyone sees you it's "HEY! BAD DOG!" (-5 seconds and nobody nearby will feed you for a while). The market has food stalls, food trucks (hot chips, tacos, ice cream, pizza), picnic tables, bunting, and a seagull that swoops for snacks you haven't picked up yet.
- **Bird Chase** (Park, Beach, Dog Park, some rainy or at night): side-on. It opens with a little scene (about 9 seconds; press Space, click or tap to skip it): your dog's sniffing along... "WAIT..." "WAIT, WHAT'S THAT I SMELL?" ...sniffs harder... "OH MY GOD! PIZZA!" and a happy wiggle in a burst of hearts. It trots over, and a magpie (a seagull at the beach) swoops down and grabs it ("MINE!"). "NO! THAT'S MY PIZZA!" Then the dog runs by itself, fast, barking away at the bird (WOOF! ARF! WOOF WOOF!), and you jump: **Space / Up / W**, a click, or a tap anywhere on a phone; hold it for a higher jump. In the way: fallen branches, logs, bushes, puddles, knocked-over bins, cones, soccer balls and skateboards rolling at you, and other dogs trotting at you (the timing has to be just right). At the beach it's sandcastles, buckets, eskies, rock pools, seaweed, rocks, scuttling crabs and bouncing beach balls; at the dog park, agility jumps, water troughs and lots more dogs. Obstacles come singly or in quick runs of **2 to 5** (jump, land, jump straight away; longer runs later on and on Hard). **Puddles and rock pools** come in every size, the biggest needing your longest, best-timed jump. **Park benches** are too long to jump: jump up onto the seat, then jump again over the far armrest; sometimes there are **two in a row** (hop seat to seat; dropping into the gap is fine, just jump back up). The path **rises and dips** over gentle humps (with bones over the top). In the park there are **footbridges** over a stream, some with a plank missing: fall in and it's a trip. At the beach, patches of **soft sand** slow you for a moment ("SLOWED!"). **Boost snacks** (sparkly cheese) give a couple of seconds of zoom ("ZOOM!", speed lines); if you've tripped, one wins your place back behind the bird ("CAUGHT UP!"), though the trip still counts. Once in every Bird Chase there's a **pond** too wide to jump (a lily pond in the park, a rock pool at the beach, a pond at the dog park) with **three big stepping stones** (biggest on Easy): "HOP ACROSS!", then stone, stone, stone, bank, one jump straight after another. On Easy and Medium the stones are a full jump apart: press as you land, hold, and you land in the same spot on the next one; on Hard they're a little closer. In the air your dog holds one legs-out pose. Fall in and it's a trip; the dog climbs out on the far side. Trip and you fall behind (the bird pulls ahead); trip too often and it gets away (replay). **Difficulty:** Easy is slower (gaps are wider and runs are short, puddles and the pond's gaps are smaller), 60 seconds, and you can trip **3 times**; Medium is 60 seconds and **2 trips**; Hard is about 20% faster than Medium, denser (runs of 4 and 5 jumps are common, puddles right up to your longest jump), **90 seconds**, and **one trip** and it gets away. In the last 3 seconds the dog closes right in, barking non-stop (WOOF WOOF WOOF!), the bird panics ("EEK!", "OK OK!") and drops the pizza: the dog eats it, very happy, in a shower of hearts. Bones float over some obstacles. Stars: 1 for getting the pizza back, 2 with no trips, 3 with no trips and 3/4 of the bones. It runs fast and gets faster through the run, and each Bird Chase is a little faster and busier than the last. Its own high-energy music (184 BPM, faster in the last 5 seconds).
- **Lizard Boop** (two in the Veggie Garden, two in the Pool Yard, one in the Veggie Garden at night with geckos): a small yard with **four garden beds** in a 2 × 2 grid, 4 holes in each, with stepping-stone paths between them, seen a little closer in than the other levels (all four beds on screen). Lizards pop their heads up, look about, flick their tongues, and duck back down after a couple of seconds, and they like popping up away from wherever you are, so waiting in the middle doesn't pay. Run up to one while it's up and boop it on the nose. Boop 15 before the clock runs out: it starts short (25 / 20 / 15 seconds on Easy / Medium / Hard) and **every boop adds 3 seconds** ("+3 SEC" by the clock). Quick boops in a row make a combo. Hard has quicker lizards, more up at once, and the odd blue-tongue that opens wide and hisses (a blue "!"): boop that one and it bites (-3 seconds). Stars: all 15 with 20+ seconds left = 3, 8+ = 2, otherwise 1.
- **Kitchen** (Breakfast, Lunch, Dinner, Sunday Roast, Midnight Snack): red light, green light. Your owner cooks along the benches at the top; your dog starts on the rug at the bottom ("kitchen!" is the command to sit back out of the kitchen). Food falls off the bench now and then and rolls (sausages, tomatoes, peas) or skids (toast, cheese) to a spot somewhere on the floor. A **traffic light** (top right, and a small one beside the owner) says when you can move: **green** while they cook with their back turned (humming): move. Under the light, a **NOTICED** meter fills while you walk (slowly) or run (fast) on green; sneaking doesn't fill it, and standing still or sneaking lets it drain. A bark fills it at once. When it's full it's "HUH?" and they turn round. **Amber** for a moment when the humming stops, before they turn round or set off along the benches: stop!; **red** while they walk side-on (the light says SNEAK ONLY: a sneak gets past them, anything faster is seen), or turn or look (FREEZE!: don't move at all). Seen on red (or standing right under them while they look) and it's "HEY! OUT OF THE KITCHEN, NAUGHTY BOY!" (or GIRL), a strike, and your dog trots back to the rug. **Three strikes** (TOLD OFF, under the meter) and you're kicked out: replay the level. Sneaking is quicker in the Kitchen than anywhere else (70% of walking speed instead of 45%). Snaffle 10 bits in 90 seconds; bits left too long get swept up. On Hard the amber warning is shorter, and from the third Kitchen the humming sometimes stops as a fake-out (amber, then back to green). Stars for time to spare.
- Menace Run, Fetch, Bird Chase, Lizard Boop and Kitchen need 1 star to unlock the next level.
- In the rain, special levels start with the raincoat on (no raincoat hunt). At the rainy market, shoppers carry umbrellas; the night market is strung with lights; Market II is packed, stingier, and the seagull's hungrier.

- **Park:** treats in the open and hidden in bushes, plus a golden bone.
- **Veggie Garden:** 28 raised beds of carrots, tomatoes, peas, strawberries, corn, eggplant and cucumber, ripening at random (grab them before they rot). Arches over the paths, trellises, pots and urns, a fountain plaza with a Staffy statue, benches, a wheelbarrow, a bird bath and a scarecrow. It also has a **beehive**: its honey is a bonus treat, but mind the bees. The **first sting** makes your dog YELP!: 20% speed for 5 seconds, the sniff bar all but emptied, a hard screen shake and a red flash (and 2.5 seconds' grace before another can sting). A **second sting** sends you to the vet and ends the level; a bee by the clock shows you've had your warning.
- **Pool Yard:** a deck with the BBQ (sausages and burgers), table and loungers; the pool with a ring and a lilo (sprint or zoom into it and you fall in); a lawn with a round table under an umbrella, a dog house, a shed, a rotary clothesline, a mower, gnomes, big shade trees; and **sprinklers** that tick, then spray every 30 seconds.
- **Tug of war (backyards and the dog park):** about half the time the other dog waits on the lawn with a rope, and at the dog park 1-2 dogs always bring one (each with its own strength). Walk up to start, then tap Left and Right in turn to pull the knot your way (about 10 taps a second on Medium). Watch for the GRRR and crouch: tap fast to brace, or a big YANK pulls the knot back. Win: +75 points and +5 seconds. Lose: no penalty.
- **House, Garage, Vet:**
  - **House:** kitchen with an island and dining table, lounge with sofa, armchairs, bookshelves and lamps (they glow), bedroom, bathroom and laundry.
  - **Garage:** two cars, a workbench, tall shelving, box piles, a fridge, a sink, a mower and a hose. By day the roller door's up and the lights are on; at night it's dark, lit by ceiling lights (some flicker).
  - **Hazards:** sleeping household cats (sneak past, don't run!), a robot vacuum, slippery spills and oil, and the vet with her thermometer.
  - **Distractions:** mice, bugs, toys and the TV.
- **Dog Park:** an agility course (jumps, a tunnel to run through, weave poles, an A-frame). Other dogs (red, blue, fawn and chocolate Staffies) wander about: if one reaches you it stops to play, holding you up for a moment, and now and then one sniffs out a snack and eats it (the snack turns up again somewhere else a few seconds later).
- **Beach:** most snacks are buried. Stop on a sand mound and your dog digs; sniffing shows which mounds really have snacks (the rest are shells). Big waves wash up the sand every so often and soak you; crabs scuttle off to the water when chased; seagulls fly over. **Sandcastles** dot the sand: run into one to smash it, and it might hide a snack, a crab (which bolts, and your dog can't resist chasing it), or just sand. **Beach-goers** (by day; just a hardy few in the rain, nobody at night): swimmers out past the waves, sunbakers on their towels (trot right over them: "OH! SILLY DOG!"), readers under the umbrellas, and kids building sandcastles. Flatten a kid's castle and they burst into tears while a grown-up asks "OH! WHOSE DOG IS THAT?" (just for fun).
- **Pet Store:** aisles of shelves, fish tanks, birds and a dog wash. Staff patrol the aisles and see what's in front of them: if one spots you they chase you, and if they catch you it's BATH TIME (carried to the dog wash, -3 seconds, soaked). Break their line of sight to get away.
- **House at Night:** dark and moonlit, the owner asleep in bed and every cat asleep. Running, zoomies, barking at distractions and squeaky toys fill the NOISE meter (standing still lets it settle). Loud noise wakes nearby cats, and a full meter wakes the owner, which ends the round.
- **Night outdoors:** dark and moonlit, with lamp posts along the paths. No butterflies: moths, and fireflies glowing in the dark (chase-able). Birds and lizards are asleep, frogs are out. Garden: porch light and fairy lights over the patio, and the **bees are asleep** (the honey is safe). Pool Yard: the pool lights glow. Dog Park: only a few dogs. Beach: more crabs. No noise meter outdoors.
- **Night indoors:** lamps off, a NOISE meter.
  - **Garage at Night:** a full meter wakes the owner (the round ends).
  - **Vet at Night:** the vet's gone home; the pets in carriers are asleep (noise wakes them, and they yap, making more noise). A **janitor** mops the floors, leaving slippery wet patches. Noise brings him over to look; a full meter sets him running; and he spots you if you get close (he's busy mopping, so not from far). Caught: "SHOO!", a slosh of mop water, -3 seconds, back to the door.
  - **Pet Store at Night:** closed; a **security guard** with a torch patrols the aisles (sees a long way in front, less if you sneak). Noise and crashes bring them over. Caught: "OUT YOU GO!", -3 seconds, back to the door.
- **Rain:**
  - More mud (slippery, and it leaves paw prints), fewer cats, frogs instead of lizards, fewer birds.
  - Rain slows your dog until you find the **raincoat**.

### Finding snacks
Each place has more snacks the more ground there is to cover (indoors is a little denser), and mixes these ways of finding them. A sniff (S) makes every hiding place with a snack in it glow; empty ones don't.
- **On the ground**, and **trails** of 3-4 of the same snack in a row (a dropped bag): eat them in a row for a big combo.
- **In cover:** under bushes and tables.
- **Up on tables:** coffee tables, side tables, the dining table, kitchen island, bedside tables, the vet's desk and exam tables, the checkout, the patio table. Walk up beside the table to grab it.
- **Buried:** stop on a mound to dig. Every outdoor place has some (soil mounds on grass, sand at the beach), and some are empty.
- **Knock over:** hold A and charge into a bin, box pile, paint tins, pet-food bags, an esky or some laundry baskets. CRASH: it tips over and a snack might fall out, and from then on you (and everyone else) can walk straight through the mess. It's loud: sleeping cats nearby wake up, it fills the night-time noise meter, and in the pet store a staff member comes to see what happened.
- **Rummage:** stand still beside a sofa, armchair, dog bed, toy box, shoe rack, hose pile, toolbox, magazine rack or some laundry baskets, and your dog searches it (quietly).
- **Veggie Garden:** about half the snacks are produce picked from the beds; the rest are found the ways above.

### Mischief (naughty but fun, bonus points)
None of this is needed to finish a level, but each naughty act scores bonus points (full points the first time in a round, less for repeats) and shows on the results card as `MISCHIEF +85: ...`.
- **Knock it over:** charge (hold A) into pot plants, urns, gnomes, bird baths, sandcastles (stomped flat), coat racks, floor lamps, bins and boxes. The garden statue only goes over with zoomies.
- **Raid things:** stand still beside the BBQ and your dog rears up at the grill (a sausage, or "TOO HOT!"); nose open the esky; your own dog house always has a chew in it; rummage the wardrobe, dresser, wheelbarrow and beach towels; the fridge won't open ("NICE TRY.").
- **Tangle the hose:** dig at a hose pile or hose reel and it unravels into a tangled mess that trips you up for the rest of the round.
- **Smells:** 1-3 per level (fox poo, a dead fish, bin juice...). They're faint wisps until you sniff. Walk onto one and your dog rolls in it belly up, then becomes a **STINKY DOG** for 10 seconds: cats keep away and won't swipe.
- **Ducks:** on rainy outdoor levels a mum and ducklings waddle about. Walking past is fine; run or bark at them and they scatter, quacking.
- **Presents:** pick up a stick (outdoors) or a shoe (from the shoe rack) and carry it to the owner at home time. Eating a snack makes you drop it for a moment.
- **Mud and puddles:** stand still in mud to roll in it (a mud-covered dog leaves big paw prints); run through puddles in the rain to splash.
- **Bounce on the bed:** run onto the owner's bed (the daytime house): boing, boing, muddy paw prints on the duvet.
- **Drink:** stand at a water bowl, water station or bird bath to refill your RUN bar (useful, not naughty).

### The noise meter (quiet levels at night)
Noise hangs in the air: after any sound the meter holds for 2.5 seconds, then settles slowly (about 25 seconds from full). Walking adds a little, running a lot, squeaky toys and barks +0.14 each, crashes +0.25. Sneaking makes none. Zoomies are kept quieter here ("ZOOMIES! (SHHH!)"): on their own they can't fill the meter past 85%, and a single crash can't fill it on its own either. The first time the meter fills, the owner **stirs** ("MMPH...?") and the meter drops back to 70%, with OWNER STIRRING! on the HUD; let it settle below 20% and she's back to sleep. Fill it again while she's stirring and she wakes up.

### Snacks, hazards and distractions
- **Snacks** count toward the level target. Eat them within 3 seconds of each other for a **Schmoop combo**: the 2nd is worth x2, the 3rd x3, up to x5. Distractions, cat swipes, stings, soakings, a pool splash and getting caught all break the combo.
- **The last snack** gets a heartbeat while it's the only one left, then slow-motion, a camera punch-in and confetti. **Cheese and pizza** are rare: they set off **zoomies** (5 seconds of super speed; you steer but can't stop; costs half your stamina).
- **Poop break:** every 10 snacks your dog stops for 4 seconds. The poop stays there, and stepping in it slows you down.
- **Chases:** frogs hop, lizards dart, mice scurry along walls and beetles crawl about (sometimes across your path). Get close and they bolt: "WHAT'S THAT?" and your dog chases them, barking, for up to 5 seconds. Moths and butterflies flutter round flowers and bushes (4 second chase).
- **Birds:** clip a corner, cross the screen, swoop in and climb away, or flit from tree to tree and perch. Only low-flying birds close by bother the dog; some still burst out of bushes.
- **Fixations:** toys (pounce and play) and the TV (sit and watch) hold your dog's attention for 5 seconds.
- **Snake (very rare, outdoors):**
  - The mini-game: alternate Left/Right to fill the bar within 6 seconds. Harley barks it away; Bobbin grabs it and shakes it.
  - Win: +100 points and +5 seconds. Lose: **bitten!** You lose 8 seconds and limp (slower) for 6 seconds, but the round carries on.

### End of a round
When time runs out, or as soon as you've found everything, the owner pops in and calls your dog home. The results screen shows:
- **snacks #/#**, **%**, and **stars** (50% / 75% / 100%), stamped in one at a time, with your dog beside the card
- a **recap**: your best combo, where your time went (e.g. `CATS 6S - FROG 5S - POOP 4S`), and how many snacks you missed and where they were (buried, in furniture, in cover, on tables)
- **Replay Level**, **Continue to Next Level** (needs 50%), or **Return to Menu**

A vet trip (two bee stings) is a fail: no stars, and you can't continue.

Saved in this browser: best score, unlocked levels, best %, stars and round score per level, last dog, last difficulty, options.

If you leave the dog alone for 6 seconds it sits down; after a while longer it nods off.

## Project layout

```
index.html         page shell; loads the scripts in order (plus phone meta tags and the app manifest)
style.css          centres the canvas and keeps pixels crisp; styles the on-screen touch controls
manifest.json      "Add to Home Screen" app details; icon-192.png / icon-512.png are its Harley icon
js/art/painter.js  pixel painter: shapes auto-shaded with colour ramps and outlined
js/art/font.js     5x7 bitmap font and drawText()
js/art/runner.js   Bird Chase art: the thief birds (magpie, seagull) and the side-on obstacles
js/art/dogs.js     Harley & Bobbin: the DOGS table (names, colours, traits) and the code that slices
                   the dog sprite sheets into animations
js/art/dogsheets.js  the dog sprite sheets as data (generated: don't edit by hand)
js/art/people.js   the owners (one look per dog, OWNER_LOOK), the vet, pet store staff, and the beg-level guests and shoppers
js/art/animals.js  cats (incl. sleeping), frog, lizard, bird, moth, bee, mouse, beetle, snake, pet carriers
js/art/items.js    snacks, toys, poop, honey, raincoat, crop plants, stars
js/art/props.js    every prop and piece of furniture, drawn in three-quarter view with materials and detail
                   (cars, shelving, sofas, BBQ, fountain, statue, trellises...) + the robot vacuum
js/art/terrain.js  ground tiles (grass, paths, water, mud, beds, deck, pool, floors, walls...) and
                   tree/bush styles; pre-renders each level's ground
js/sprites.js      builds every sprite once at load
js/touch.js        on-screen controls for phones and tablets (joystick, buttons, tug pads, pause), which
                   send the same key presses as the keyboard; game.js tells it which screen is showing
js/audio.js        sound effects, the rain loop and the chiptune music (sunny, rainy, spooky garage, cosy
                   indoors, menu, mini-games), all synthesised in code (no audio files)
js/world.js        the 50 levels, difficulty table, snacks, a generator for each place (plus the market), the special-level dressing (Menace Run, Fetch, Beg), and the Lizard Boop yard and the Kitchen
js/game.js         game loop, input, all gameplay systems, menus, HUD and screens
art_src/           source art for the dogs: Sprite Fusion frames, and build_dog_sheets.py, which
                   lines the frames up, recolours Bobbin, adds the raincoat and bandage, and writes
                   js/art/dogsheets.js (run: python3 art_src/build_dog_sheets.py)
                   build_new_dogs.py packs the five newer dogs (each with its own cell size) from
                   art_src/spritefusion/newdogs/, and paints Whiskey from Bean's frames. Their
                   Sprite Fusion jobs are made by newdogs/make_jobs.py and run by newdogs/run_jobs.sh
                   (via art_src/sf_client.py, key in ~/.config/spritefusion/key)
```

The dogs are pixel art from Sprite Fusion, animated: trotting, sprinting (running, zoomies, chases),
creeping (when something slows them), sniffing, nervous (Harley near danger), sitting happily
(playing and at home time), squatting for the poop break, and walking toward and away from the camera.
In the rain, once the raincoat is found, the dogs switch to their own raincoat sprites.

The game draws at 800x450 with 32px tiles and scales to fill the window. Apart from the dogs (see above), all art is drawn in code: each sprite is built from shapes (ellipses, capsules, polygons) that the painter shades with a 6-step colour ramp and outlines. Scripts are plain `<script>` tags rather than ES modules, because modules don't load from `file://`.

## Online (GitHub Pages)

The game lives in a GitHub repository (https://github.com/Bushy13/schmoop-quest) and GitHub Pages serves it at https://bushy13.github.io/schmoop-quest/. Every push to the `main` branch updates the site about a minute later; friends just refresh. The workflow: make changes and test locally, commit (a saved snapshot with a message), then push (upload). The repo's **Commits** page has the full history, **Settings → Pages** shows the live link, and the **Actions** tab shows each deploy. `art_src/spritefusion/asset_ids.txt` is kept out of the repo (see `.gitignore`).

## Ideas for next steps
- A "What's that?" temptation window (give in to a distraction, or resist)
- A playable first walk that teaches the controls
- An itch.io page for the game
