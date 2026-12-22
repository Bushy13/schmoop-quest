// Bird Chase art: the side-on run after the bird that stole your pizza. The thief birds (a magpie in
// the park and dog park, a seagull at the beach), and the things lying across the path to jump.
// Every obstacle is drawn side-on, sitting on the ground: its feet are its bottom edge. The run
// itself (scenery, physics, the course) is in game.js.

const RUN_M = {
  wood: ramp('#2a1608', '#4a2a12', '#6a3e1c', '#8a5628', '#a8703a', '#c48e54'),
  bark: ramp('#1e1208', '#3a2412', '#54361c', '#6e4826', '#8a5e34', '#a87a4a'),
  cut: ramp('#4a2e12', '#8a6236', '#b0844e', '#d0a468', '#e4c088', '#f4dcae'),
  leaf: ramp('#0e2a0a', '#1e4a14', '#2e6a1e', '#3e8a28', '#5aaa3a', '#86cc5a'),
  leafDark: ramp('#0a200a', '#163a12', '#22541a', '#2e6e22', '#42882e', '#5ea444'),
  metal: ramp('#1a1e24', '#3a424c', '#58626e', '#7a8692', '#a0acb8', '#cad4de'),
  green: ramp('#0a2a14', '#14482a', '#1e6a3c', '#2a8a4e', '#44aa66', '#70cc8a'),
  red: ramp('#3a0808', '#6a1010', '#9a1a1a', '#c42a2a', '#e04a44', '#f4807a'),
  white: ramp('#4a4e58', '#9aa0aa', '#c4cad2', '#e2e6ea', '#f2f4f6', '#ffffff'),
  black: ramp('#050508', '#101016', '#1c1c24', '#2a2a34', '#3e3e4c', '#5a5a6c'),
  sand: ramp('#6a5020', '#a8844a', '#c8a060', '#dcb878', '#ecd09a', '#f8e6c0'),
  blue: ramp('#0a1a4a', '#1a3a8a', '#2a58b8', '#3e7ae0', '#6aa0f0', '#a8ccff'),
  yellow: ramp('#5a4a00', '#a88a00', '#d4b010', '#f4d42a', '#ffe866', '#fff6b0'),
  orange: ramp('#4a1a00', '#a04208', '#d0640e', '#f08a1e', '#f8ac4a', '#ffd08a'),
  stone: ramp('#2a2a30', '#4a4a54', '#66666e', '#82828a', '#a0a0a8', '#c4c4cc'),
  weed: ramp('#0a1a0a', '#1a3418', '#2a4a22', '#3a5e2c', '#4e7438', '#6a8e4a'),
  pink: ramp('#4a1a2a', '#8a3050', '#b84a6a', '#e06a8a', '#f094ae', '#ffc4d4'),
};

// A thief bird in flight, side-on, facing right, with a slice of pizza in its beak (or without, once
// it drops it). 34x26; wing: 0 up, 1 level, 2 down. kind 'magpie' (black and white) or 'gull'.
function thiefBird(kind, wing, pizza = true) {
  const s = new PixelSprite(34, 26);
  const gull = kind === 'gull';
  const B = gull ? RUN_M.white : RUN_M.black, W2 = gull ? RUN_M.stone : RUN_M.white;
  const wy = [-9, 0, 7][wing];
  // far wing
  s.part(Shape.poly([[13, 12], [20, 12], [15, 12 + wy - 2], [8, 12 + wy]]), farRamp(gull ? RUN_M.stone : RUN_M.black));
  // tail and body
  s.part(Shape.union(Shape.poly([[8, 13], [1, 10], [1, 16], [8, 16]]), Shape.ellipse(15, 14, 8, 4.6)), B);
  if (!gull) s.part(Shape.ellipse(13, 12.5, 4, 2), W2, { clip: true, outline: false }); // the magpie's white back patch
  if (gull) s.part(Shape.ellipse(15, 16, 6, 2.2), RUN_M.white, { clip: true, outline: false });
  // head and beak
  s.part(Shape.ellipse(23, 11, 4.6, 4.2), B);
  const beak = gull ? '#e8b020' : '#a8aab4';
  s.part(Shape.poly([[26.5, 10], [32, 11.5], [26.5, 13]]), ramp('#3a3020', beak, beak, beak, '#f4f0e0', '#ffffff'), { merge: false });
  if (gull) s.set(30, 12, '#d03020');
  s.set(24, 9, gull ? '#f0d020' : '#e0e0e0'); s.set(24, 10, '#101010'); s.set(25, 10, '#101010');
  // near wing (with a white bar on the magpie)
  s.part(Shape.poly([[12, 13], [21, 13], [17, 13 + wy - 1], [9, 13 + wy + 2]]), gull ? RUN_M.stone : RUN_M.black, { merge: false });
  if (!gull) s.tint(Shape.poly([[13, 13], [19, 13], [16, 13 + wy * 0.5], [11, 13 + wy * 0.5 + 1]]), [RUN_M.black.b, RUN_M.black.l, RUN_M.black.s, RUN_M.black.h], RUN_M.white.l);
  if (gull) s.dots([[10, 13 + wy + 1], [9, 13 + wy + 2]], '#2a2a30'); // black wing tips
  // the feet tucked up
  s.dots([[16, 19], [18, 19]], '#5a4a3a');
  // the pizza slice hanging from the beak: a wedge, crust up
  if (pizza) {
    s.part(Shape.poly([[27, 13], [33, 13], [30, 24]]), RUN_M.yellow, { merge: false });
    s.line(27, 13, 33, 13, '#c47a2a'); s.line(27, 14, 33, 14, '#e09a4a');
    s.dots([[29, 16], [31, 17], [30, 20]], '#c42a2a');
  }
  return s.toCanvas();
}

// ---- Obstacles (side-on, bottom edge on the ground) ----
function runBranch() { // a fallen branch with twigs and a few leaves: low and long
  const s = new PixelSprite(42, 14);
  s.part(Shape.capsule(3, 11, 39, 10, 2.4, 1.6), RUN_M.bark);
  s.part(Shape.capsule(14, 10, 18, 3, 1.1, 0.7), RUN_M.bark, { merge: false });
  s.part(Shape.capsule(27, 10, 33, 4, 1.1, 0.7), RUN_M.bark, { merge: false });
  s.part(Shape.union(Shape.ellipse(18, 3, 3, 2.2), Shape.ellipse(33, 4, 3, 2), Shape.ellipse(40, 9, 2.4, 2)), RUN_M.leaf, { merge: false });
  return s.toCanvas();
}
function runLog() { // a big cut log, rings showing on the end
  const s = new PixelSprite(46, 22);
  s.part(Shape.rect(4, 2, 38, 19, 4), RUN_M.bark);
  for (const x of [12, 22, 31]) s.line(x, 4, x + 2, 19, RUN_M.bark.d);
  s.part(Shape.ellipse(41, 11.5, 5, 9.5), RUN_M.cut, { merge: false });
  s.part(Shape.ellipse(41, 11.5, 2.6, 5.5), RUN_M.cut, { merge: false, outline: false });
  s.set(41, 11, RUN_M.cut.d);
  s.part(Shape.ellipse(10, 2.5, 3, 1.6), RUN_M.leaf, { merge: false }); // moss
  return s.toCanvas();
}
function runBush() { // a small round bush
  const s = new PixelSprite(32, 26);
  s.part(Shape.union(Shape.ellipse(16, 15, 14, 10), Shape.ellipse(10, 11, 7, 7), Shape.ellipse(21, 9, 8, 7.5)), RUN_M.leaf);
  s.dots([[8, 9], [19, 5], [24, 8], [13, 14], [22, 15]], RUN_M.leaf.h);
  s.dots([[11, 18], [18, 20], [25, 17]], RUN_M.leaf.d);
  s.rect(4, 25, 24, 1, RUN_M.leaf.o);
  return s.toCanvas();
}
function runBin() { // a wheelie bin knocked over, lid open, rubbish spilling out
  const s = new PixelSprite(44, 22);
  s.part(Shape.poly([[2, 4], [32, 2], [32, 21], [4, 21]]), RUN_M.green);
  s.part(Shape.ellipse(6, 18, 3.4, 3.4), RUN_M.black, { merge: false }); // a wheel
  s.part(Shape.rect(31, 1, 3, 20), RUN_M.green, { merge: false });       // the rim
  s.part(Shape.poly([[34, 1], [38, 3], [37, 7], [34, 6]]), RUN_M.green, { merge: false }); // lid flapped open
  s.part(Shape.union(Shape.ellipse(37, 18, 4, 3), Shape.rect(39, 19, 4, 2)), RUN_M.white, { merge: false }); // a bag and a can
  s.part(Shape.rect(35, 13, 3, 5), RUN_M.red, { merge: false });
  s.line(10, 6, 28, 5, RUN_M.green.l);
  return s.toCanvas();
}
function runBall(kind) { // soccer ball, beach ball or tennis ball
  const r = kind === 'beach' ? 9 : kind === 'tennis' ? 4 : 10, d = Math.ceil(r * 2) + 2;
  const s = new PixelSprite(d, d), c = d / 2;
  if (kind === 'beach') {
    s.part(Shape.ellipse(c, c, r), RUN_M.white);
    s.tint(Shape.poly([[c, c], [c - r, c - r], [c, c - r]]), Object.values(RUN_M.white), RUN_M.red.b);
    s.tint(Shape.poly([[c, c], [c + r, c - 2], [c + r, c + r]]), Object.values(RUN_M.white), RUN_M.blue.b);
    s.tint(Shape.poly([[c, c], [c - r, c + 2], [c - 2, c + r]]), Object.values(RUN_M.white), RUN_M.yellow.b);
  } else if (kind === 'tennis') {
    s.part(Shape.ellipse(c, c, r), ramp('#3a4a00', '#7a9a00', '#a8c810', '#ccec2a', '#e4fa6a', '#f6ffb0'));
    s.line(c - 2, c - 3, c + 2, c + 3, '#ffffff');
  } else {
    s.part(Shape.ellipse(c, c, r), RUN_M.white);
    const q = r / 6.5; // (the pattern drawn for a 6.5 ball, scaled up)
    s.part(Shape.poly([[c - 1.5 * q, c - 2 * q], [c + 2 * q, c - 2 * q], [c + 2.5 * q, c + 1.5 * q], [c, c + 3 * q], [c - 2.5 * q, c + 1.5 * q]]), RUN_M.black, { merge: false, outline: false });
    for (const [dx, dy] of [[-5, -2], [4, -4], [4, 3], [-4, 4], [0, -6]]) s.part(Shape.ellipse(c + dx * q, c + dy * q, 1.4, 1.4), RUN_M.black, { merge: false, outline: false });
  }
  return s.toCanvas();
}
// A long park bench, side-on: slats, an armrest at each end, iron legs. 150 wide, the seat 20 up,
// the armrests 10 above that (RUN_BENCH gives the numbers game.js uses to land on it)
const RUN_BENCH = { w: 150, seat: 20, arm: 30, armW: 7 };
function runBench() {
  const { w, seat, arm, armW } = RUN_BENCH, H = 44;
  const s = new PixelSprite(w, H), G = H - 1;
  s.part(Shape.rect(4, G - arm - 12, w - 8, 5, 1), farRamp(RUN_M.wood));             // the backrest, behind
  s.part(Shape.rect(4, G - arm - 5, w - 8, 3), farRamp(RUN_M.wood));
  for (const x of [14, w / 2 - 2, w - 18]) s.part(Shape.rect(x, G - arm - 12, 3, arm - seat + 13), farRamp(RUN_M.metal)); // back posts
  s.part(Shape.rect(1, G - seat, w - 2, 4, 1), RUN_M.wood);                             // the seat
  s.line(3, G - seat + 1, w - 4, G - seat + 1, RUN_M.wood.h);
  for (const x of [6, w - 12]) s.part(Shape.rect(x, G - seat + 3, 5, seat - 2), RUN_M.metal); // legs
  s.part(Shape.rect(w / 2 - 3, G - seat + 3, 5, seat - 2), RUN_M.metal);
  for (const x of [0, w - armW]) s.part(Shape.rect(x, G - arm, armW, arm - seat + 1, 2), RUN_M.metal, { merge: false }); // armrests
  return s.toCanvas();
}
function runCone() {
  const s = new PixelSprite(16, 22);
  s.part(Shape.poly([[8, 1], [12.5, 19], [3.5, 19]]), RUN_M.orange);
  s.tint(Shape.rect(4, 9, 8, 3), Object.values(RUN_M.orange), '#ffffff');
  s.part(Shape.rect(1, 19, 14, 3), RUN_M.orange, { merge: false });
  return s.toCanvas();
}
function runSkateboard() {
  const s = new PixelSprite(40, 14);
  s.part(Shape.union(Shape.rect(4, 3, 32, 4, 2), Shape.capsule(1.5, 1.5, 5, 5, 1.5), Shape.capsule(35, 5, 38.5, 1.5, 1.5)), RUN_M.red);
  s.rect(8, 8, 3, 2, '#9aa0a8'); s.rect(29, 8, 3, 2, '#9aa0a8');                    // the trucks
  for (const x of [9.5, 30.5]) s.part(Shape.ellipse(x, 10.5, 3, 3), RUN_M.yellow, { merge: false });
  return s.toCanvas();
}
function runSandcastle() {
  const s = new PixelSprite(30, 28);
  s.part(Shape.rect(2, 14, 26, 14), RUN_M.sand);
  for (const x of [2, 11, 20]) s.part(Shape.rect(x, 6, 8, 9), RUN_M.sand);
  for (const x of [2, 11, 20]) s.dots([[x + 1, 5], [x + 4, 5], [x + 7, 5]], RUN_M.sand.b);
  s.part(Shape.rect(12, 20, 6, 8, 2), ramp('#2a1a08', '#4a2e12', '#5a3a1a', '#6a4422', '#7a5030', '#8a5e3a'), { merge: false }); // the door
  s.line(15, 0, 15, 5, '#3a2a1a'); s.rect(16, 0, 4, 3, '#e04a44');                 // a little flag
  return s.toCanvas();
}
function runBucket() {
  const s = new PixelSprite(22, 18);
  s.part(Shape.poly([[2, 4], [14, 4], [12.5, 17], [3.5, 17]]), RUN_M.blue);
  s.line(2, 4, 14, 4, RUN_M.blue.h);
  s.line(3, 3, 8, 0, '#d0d0d0'); s.line(8, 0, 13, 3, '#d0d0d0');                   // handle
  s.part(Shape.union(Shape.rect(16, 4, 2, 11), Shape.poly([[14.5, 13], [19.5, 13], [19, 17], [15, 17]])), RUN_M.yellow, { merge: false }); // spade
  return s.toCanvas();
}
function runEsky() {
  const s = new PixelSprite(32, 22);
  s.part(Shape.rect(1, 6, 30, 16, 2), RUN_M.blue);
  s.part(Shape.rect(0, 3, 32, 5, 2), RUN_M.white, { merge: false });
  s.part(Shape.rect(11, 0, 10, 3, 1), RUN_M.white, { merge: false });
  s.line(4, 12, 27, 12, RUN_M.blue.l);
  return s.toCanvas();
}
function runRock() {
  const s = new PixelSprite(28, 18);
  s.part(Shape.union(Shape.ellipse(13, 12, 12, 7), Shape.ellipse(19, 9, 7, 6)), RUN_M.stone);
  s.dots([[8, 9], [17, 6], [22, 8]], RUN_M.stone.h);
  s.part(Shape.ellipse(9, 7, 4, 2), RUN_M.weed, { merge: false, outline: false });
  return s.toCanvas();
}
function runSeaweed() { // a low, slippery heap of seaweed
  const s = new PixelSprite(34, 9);
  s.part(Shape.union(Shape.ellipse(17, 7, 16, 3.5), Shape.ellipse(10, 5, 6, 3), Shape.ellipse(24, 5, 6, 3)), RUN_M.weed);
  s.dots([[6, 4], [15, 3], [27, 4], [20, 6]], RUN_M.weed.h);
  return s.toCanvas();
}
function runHurdle() { // an agility jump: two striped wings and a pole
  const s = new PixelSprite(30, 32);
  for (const x of [1, 24]) { s.part(Shape.rect(x, 2, 5, 30, 1), RUN_M.white); for (let y = 5; y < 30; y += 6) s.tint(Shape.rect(x, y, 5, 3), Object.values(RUN_M.white), RUN_M.blue.b); }
  s.part(Shape.rect(4, 12, 22, 3, 1), RUN_M.yellow, { merge: false });
  for (const x of [8, 14, 20]) s.rect(x, 12, 2, 3, RUN_M.red.b);
  return s.toCanvas();
}
function runBowl() { // a big water trough for the dogs
  const s = new PixelSprite(26, 12);
  s.part(Shape.poly([[1, 2], [25, 2], [22, 11], [4, 11]]), RUN_M.metal);
  s.part(Shape.rect(3, 2, 20, 2), RUN_M.blue, { merge: false, outline: false });
  return s.toCanvas();
}
function runPuddle(w, kind = 'water') { // drawn flat on the path: a shiny puddle (or a rock pool)
  const s = new PixelSprite(w, 7), c = kind === 'rock' ? ramp('#0a2a3a', '#1a4a6a', '#2a6a8a', '#3a8aaa', '#6ab0cc', '#a8dcee') : ramp('#1a2a44', '#2e4a6e', '#44668e', '#5a82aa', '#88aacc', '#c0daf0');
  s.part(Shape.ellipse(w / 2, 4, w / 2 - 0.5, 3), c);
  s.line(w * 0.25, 3, w * 0.45, 3, c.h); s.set(Math.round(w * 0.65), 4, c.h);
  if (kind === 'rock') { s.part(Shape.ellipse(3, 4, 3, 3), RUN_M.stone, { merge: false }); s.part(Shape.ellipse(w - 3, 4, 3, 3), RUN_M.stone, { merge: false }); }
  return s.toCanvas();
}

function buildRunnerSprites() {
  const birds = {};
  for (const kind of ['magpie', 'gull']) {
    const fly = [0, 1, 2, 1].map(w => thiefBird(kind, w, true)), empty = [0, 1, 2, 1].map(w => thiefBird(kind, w, false));
    birds[kind] = { fly, empty, flyLeft: fly.map(flipCanvas), emptyLeft: empty.map(flipCanvas) };
  }
  return {
    birds,
    obstacles: {
      branch: runBranch(), log: runLog(), bush: runBush(), bin: runBin(), soccer: runBall('soccer'), beachBall: runBall('beach'), tennis: runBall('tennis'),
      bench: runBench(), cone: runCone(), skateboard: runSkateboard(), sandcastle: runSandcastle(), bucket: runBucket(), esky: runEsky(),
      rock: runRock(), seaweed: runSeaweed(), hurdle: runHurdle(), bowl: runBowl(),
      puddle: [36, 46, 56].map(w => runPuddle(w)), rockpool: [40, 52].map(w => runPuddle(w, 'rock')),
    },
  };
}
