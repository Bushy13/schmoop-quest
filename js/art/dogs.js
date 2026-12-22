// The dogs: Harley and Bobbin, drawn with Sprite Fusion. The frames are packed into sprite sheets
// by art_src/build_dog_sheets.py (Bobbin is Harley recoloured: white coat, pink nose and collar,
// plus raincoat and bandaged versions) and stored as data URLs in js/art/dogsheets.js.
// Views: side (facing right, mirrored for left), front (walking toward the camera) and back.
// The DOGS table below is the gameplay info and colours for each dog.

const DOGS = {
  harley: {
    name: 'HARLEY', pronoun: 'he',
    desc: 'BLACK STAFFY',
    trait: 'anxious',
    traitName: 'ANXIOUS', traitColour: '#9ad0ff',
    howto: ['WARNING BUBBLES OVER CATS AND CRITTERS.', 'SHIVERS NEAR CATS, AND BIRDS SPOOK HIM.'],
    traitLines: ['+ SPOTS CATS AND CRITTERS EARLY', '- NERVOUS NEAR CATS AND BIRDS'],
    coat: ramp('#111218', '#20222c', '#2c2f3b', '#3a3e4d', '#566076', '#8a95ae'),
    chest: ramp('#5a5e6c', '#9296a8', '#bfc3d0', '#e6e8f0', '#f5f6fa', '#ffffff'),
    collar: ramp('#0f3a14', '#1a6522', '#23892c', '#2eb03a', '#5cd366', '#a0f0a4'),
    nose: '#0a0a0e', noseShine: '#7a8094', eye: '#07070c', eyeShine: '#ffffff', brow: '#566076',
    mouthLine: '#111218', crease: '#08060c', innerEar: '#4a2a34',
    tongue: null,
  },
  bobbin: {
    name: 'BOBBIN', pronoun: 'she',
    desc: 'WHITE STAFFY',
    trait: 'deaf',
    traitName: 'DEAF', traitColour: '#ff9ab5',
    howto: ['NEVER SLOWS DOWN NEAR DANGER, BUT GETS', 'NO WARNINGS - AND SHE CHASES BIRDS.'],
    traitLines: ['+ NEVER SLOWS DOWN NEAR DANGER', '- NO EARLY WARNINGS, CHASES BIRDS'],
    coat: ramp('#5b4b43', '#a39283', '#c9bcae', '#e9e1d6', '#f6f1ea', '#ffffff'),
    chest: ramp('#5b4b43', '#b9ab9d', '#ddd3c8', '#f5f0e9', '#fbf9f5', '#ffffff'),
    collar: ramp('#5e1233', '#a3245b', '#cc3a78', '#ec5596', '#f78bb8', '#ffc4dc'),
    nose: '#e0607f', noseShine: '#ffc2d2', eye: '#2a1a1a', eyeShine: '#ffffff', brow: '#c9bcae',
    mouthLine: '#8a6e62', crease: '#8a7064', innerEar: '#e8a0aa',
    tongue: ramp('#6e1a2c', '#b02f4f', '#d6466a', '#ec6888', '#f79aae', '#ffc8d4'),
  },
  // The new dogs (2026-12), with the traits the user gave them. The numbers here are read by game.js:
  //   rainproof: rain never slows them; big: can't fit through 1-tile gaps (Merlin);
  //   barkRange: how much further their bark sends cats and birds; chaseExtra: seconds added to every
  //   chase or fixation; chaseChance: how often a distraction gets them at all; ignoresCritters: never
  //   chases a critter or flyer; catsAvoid: cats keep away; staminaSecs: seconds added to the run bar
  //   (it lasts about 2.2s); runMult: sprint and zoomies speed; begBonus: chance a refuser gives in anyway.
  merlin: newDog('MERLIN', 'MAREMMA', 'he', 'giant', 'GENTLE GIANT', '#f4f1e8',
    ['+ NOT BOTHERED BY RAIN', '- TOO BIG FOR TIGHT GAPS'], { rainproof: true, big: true, howto: ['RAIN NEVER SLOWS HIM DOWN, BUT HE IS', 'TOO BIG FOR GAPS ONE TILE WIDE.'] }),
  bean: newDog('BEAN', 'WOLFHOUND X LAB', 'he', 'guardian', 'GUARDIAN', '#ffc46a',
    ['+ LOUD BARK SCARES CATS FROM FURTHER', '- EASILY DISTRACTED: CHASES 1S LONGER'], { barkRange: 1.5, chaseExtra: 1, howto: ['HIS BIG BARK SCARES CATS FROM FURTHER,', 'BUT HE CHASES THINGS 1S LONGER.'] }),
  whiskey: newDog('WHISKEY', 'WOLFHOUND X LAB', 'she', 'puppy', 'PUPPY!', '#ffd84a',
    ['+ RUN BAR LASTS 2S LONGER', '+ BETTER AT BEGGING', '- CHASES THINGS 2S LONGER'], { staminaSecs: 2, chaseExtra: 2, begBonus: 0.1, howto: ['PUPPY ENERGY: RUN BAR LASTS 2S LONGER', 'AND BEGS WELL, BUT CHASES 2S LONGER.'] }),
  sparkles: newDog('SPARKLES', 'CHINESE CRESTED', 'he', 'chill', 'NOT TOO FUSSED', '#b8e0ff',
    ['+ ONLY CHASES THINGS HALF THE TIME', '- SORE HIP: RUN BAR 1S SHORTER'], { chaseChance: 0.5, staminaSecs: -1, howto: ['ONLY CHASES THINGS HALF THE TIME, BUT', 'A SORE HIP: RUN BAR 1S SHORTER.'] }),
  dashy: newDog('DASHY', 'KLEE KAI', 'she', 'queen', 'YOUR QUEEN!', '#d9a6ff',
    ['+ CATS AVOID HER, IGNORES CRITTERS', '+ NOT BOTHERED BY RAIN', '- RUN AND ZOOMIES 30% SLOWER'],
    { rainproof: true, ignoresCritters: true, catsAvoid: true, runMult: 0.7, stepRate: 1.45,
      howto: ['CATS AVOID HER, SHE IGNORES CRITTERS', 'AND RAIN. RUN & ZOOMIES 30% SLOWER.'] }), // stepRate: very small, quick steps
};
function newDog(name, desc, pronoun, trait, traitName, traitColour, traitLines, extra = {}) {
  return Object.assign({ name, desc, pronoun, trait, traitName, traitColour, traitLines, tongue: null }, extra);
}
const DOG_ORDER = ['harley', 'merlin', 'bean', 'whiskey', 'sparkles', 'bobbin', 'dashy'].filter(id => DOG_SHEET_DATA[id]);

// Every frame is a 64x66 cell with the feet at (32, 62)
const DOG_W = DOG_SHEET.cellW, DOG_H = DOG_SHEET.cellH, DOG_FOOT_X = DOG_SHEET.footX, DOG_FOOT_Y = DOG_SHEET.footY;
const RAINCOAT = ramp('#6a4a00', '#b88a00', '#dcaa10', '#f6cc2a', '#ffe066', '#fff3b0');
const solid = c => ramp(c, c, c, c, c, c);
// Each dog's face (cropped from the front view), for the tug-of-war meter
const DOG_FACE = {};

// Bigger and smaller dogs have bigger and smaller cells. A frame's feet are always at the middle of
// its bottom edge, 4 pixels up: FX/FY give that point for any frame, and drawDogCell draws a frame
// scaled by k so its feet land where a standard 64x66 cell's would, drawn at (x, y).
const FX = img => img.width / 2, FY = img => img.height - (DOG_H - DOG_FOOT_Y);
function drawDogCell(ctx, img, x, y, k, ky = k) {
  ctx.drawImage(img, x + (DOG_FOOT_X - FX(img)) * k, y + (DOG_FOOT_Y - FY(img)) * ky, img.width * k, img.height * ky);
}
// Each dog's cell size (the new dogs' sheets carry their own; Harley's size otherwise)
const dogCell = id => (DOG_SHEET.cells && DOG_SHEET.cells[id]) || { w: DOG_W, h: DOG_H };

const blankCell = (w = DOG_W, h = DOG_H) => Object.assign(document.createElement('canvas'), { width: w, height: h });

// Where the mouth is in a frame (cell coordinates), found from the pixels and remembered, so a
// carried stick or shoe sits in the jaws whatever the head is doing. face: 1 right, -1 left, 0 front.
const MOUTHS = new WeakMap();
function mouthOf(frame, face) {
  if (MOUTHS.has(frame)) return MOUTHS.get(frame);
  const W = frame.width, H = frame.height, s = W / DOG_W;
  const px = frame.getContext('2d').getImageData(0, 0, W, H).data, on = (x, y) => px[(y * W + x) * 4 + 3] > 0;
  let top = -1;
  for (let y = 0; y < H && top < 0; y++) for (let x = 0; x < W; x++) if (on(x, y)) { top = y; break; }
  if (top < 0) return null; // not decoded yet: try again next frame
  let m;
  if (!face) m = { x: FX(frame), y: top + Math.round(13 * s) }; // front view: the chin, just under the nose
  else {
    // The tip of the nose is the furthest-forward pixel in the head band; the mouth is under it
    let nx = face > 0 ? -1 : W, ny = 0;
    for (let y = top; y < Math.min(H, top + 24 * s); y++) for (let x = 0; x < W; x++)
      if (on(x, y) && (face > 0 ? x > nx : x < nx)) { nx = x; ny = y; }
    const bx = nx - face * 4;
    let by = ny; while (by < H - 1 && by < ny + 10 * s && on(bx, by + 1)) by++;
    m = { x: bx, y: by };
  }
  MOUTHS.set(frame, m);
  return m;
}

// Builds every frame for one dog: { right, left, down, up } x animation, plus `bandaged`.
// Side animations: idle, run (a happy trot), sprint (flat out), sniff, nervous, squat (the poop break), sitDown,
// happy (sitting, tongue out, wagging), slow (creeping along). Front and back: idle, run.
// The canvases exist straight away and are filled in as soon as the sheet image has decoded.
function buildDogSprites(d, coat = false) {
  return buildSheetSprites(DOG_ORDER.find(k => DOGS[k] === d), coat);
}

// ---- Fallback moves made in code from the Sprite Fusion frames ----
// roll, stand, shakeWet, woof and drink now have real Sprite Fusion strips in the sheets; these are only
// used where a sheet has none. howl (nose to the moon) is always made here.
// Each derived cell is drawn once the sheet has loaded, after the frames it's made from.
const DOG_TOP = 24; // roughly where the top of the dog's back/ears sits in a cell
function deriveMoves(out, jobs, cell, lazy) {
  const DOG_W = cell.w, DOG_H = cell.h, DOG_FOOT_Y = cell.h - 4, DOG_TOP = cell.h - 42;
  const R = out.right, make = draw => {
    const c = blankCell(DOG_W, DOG_H);
    jobs.push(() => { const g = c.getContext('2d'); g.imageSmoothingEnabled = false; draw(g); });
    return c;
  };
  // Squash the frame vertically about the ground (s from 1 to -1 is a roll round the long axis:
  // negative is upside down, back on the ground), shifting each source row by xoff(row)
  const squash = (g, src, s, xoff = () => 0) => {
    const ty = s >= 0 ? DOG_FOOT_Y - DOG_FOOT_Y * s : DOG_FOOT_Y - DOG_TOP * s;
    for (let y = 0; y < DOG_H; y++) {
      const sy = Math.floor((y + 0.5 - ty) / s);
      if (sy < 0 || sy >= DOG_H) continue;
      g.drawImage(src, 0, sy, DOG_W, 1, Math.round(xoff(sy)), y, DOG_W, 1);
    }
  };
  const rotate = (g, src, px, py, a, dy = 0) => { g.translate(px, py + dy); g.rotate(a); g.drawImage(src, -px, -py); g.setTransform(1, 0, 0, 1, 0, 0); };
  // (each move is only drawn the first time it's asked for)
  const legs = ph => sy => (sy > 46 ? Math.sin(ph + sy * 0.9) * 2.5 : Math.sin(ph) * 0.8);
  const MOVES = {
    // Roll: lie down, flop over belly-up and wriggle with the legs kicking, then roll back up
    roll: idle => [1, 0.7, 0.35, -0.3, -0.62, ...[0, 1, 2, 3, 4, 5].map(k => ['wiggle', k]), -0.3, 0.35, 0.75].map(v =>
      make(g => Array.isArray(v) ? squash(g, idle, -0.72, legs(v[1] * 1.9)) : squash(g, idle, v))),
    // Stand: rear up on the back legs, nose in the air
    stand: idle => [-0.3, -0.62, -0.78, -0.78].map((a, k) => make(g => rotate(g, idle, 22, DOG_FOOT_Y, a, k === 3 ? -1 : 0))),
    // Wet-dog shake: a wave runs down the body, fast
    shakeWet: idle => [0, 1, 2, 3, 4, 5].map(k => make(g => squash(g, idle, 1, sy => Math.sin(k * 2.1 + sy * 0.28) * (sy > 50 ? 1 : 3)))),
    woof: idle => [make(g => g.drawImage(idle, 0, 0)), make(g => rotate(g, idle, 24, DOG_FOOT_Y, -0.09, -1))],
    howl: idle => [make(g => rotate(g, idle, 22, DOG_FOOT_Y, -0.26))],
  };
  const flip = frames => frames.map(f => make(g => { g.translate(DOG_W, 0); g.scale(-1, 1); g.drawImage(f, 0, 0); }));
  // Only where the sheet has no real Sprite Fusion version of the move (today, just the howl)
  for (const [name, build] of Object.entries(MOVES)) if (!(name in R)) {
    lazy(R, name, () => build(R.idle[0]));
    lazy(out.left, name, () => flip(R[name]));
  }
  if (!('drink' in R)) { lazy(R, 'drink', () => R.sniff); lazy(out.left, 'drink', () => out.left.sniff); }
}

// Any dog with a sheet in dogsheets.js: Harley, Bobbin, and the dogs at the dog park
const PARK_DOGS = ['rusty', 'blue', 'fawn', 'choc'];
function buildSheetSprites(id, coat = false) {
  const img = new Image(), cell = dogCell(id), W = cell.w, H = cell.h;
  const out = { right: {}, left: {}, down: {}, up: {} };
  const rowsOf = (DOG_SHEET.dogRows && DOG_SHEET.dogRows[id]) || DOG_SHEET.rows;
  if (coat && !DOG_SHEET_DATA[id].coat) return buildSheetSprites(id); // no raincoat (Merlin, Dashy): the plain dog
  // Each strip's canvases are only cut out of the sheet the first time the game asks for them (7 dogs,
  // plain and raincoat, every move both ways round is thousands of canvases: building them all up
  // front ran busy browsers out of memory). Anything asked for before the sheet has decoded is filled
  // in once it has.
  let loaded = false;
  const jobs = { push: job => (loaded ? job() : pending.push(job)) }, pending = [];
  const lazy = (obj, key, build) => {
    Object.defineProperty(obj, key, { configurable: true, enumerable: true, get() {
      const v = build(); Object.defineProperty(obj, key, { value: v, writable: true, configurable: true, enumerable: true }); return v;
    }, set(v) { Object.defineProperty(obj, key, { value: v, writable: true, configurable: true, enumerable: true }); } });
  };
  rowsOf[coat ? 'coat' : 'plain'].forEach((row, r) => {
    const strip = () => {
      const frames = [];
      for (let i = 0; i < row.frames; i++) {
        const c = blankCell(W, H); frames.push(c);
        jobs.push(() => c.getContext('2d').drawImage(img, i * W, r * H, W, H, 0, 0, W, H));
      }
      return frames;
    };
    if (row.anim === 'bandaged') lazy(out, 'bandaged', strip);
    else if (row.view === 'side') {
      lazy(out.right, row.anim, strip);
      lazy(out.left, row.anim, () => out.right[row.anim].map(c => {
        const f = blankCell(W, H);
        jobs.push(() => { const g = f.getContext('2d'); g.translate(W, 0); g.scale(-1, 1); g.drawImage(c, 0, 0); });
        return f;
      }));
    } else lazy(out[row.view], row.anim, strip);
  });
  if (!coat) { // the face (for the tug meter), for every dog with a sheet
    const face = DOG_FACE[id] = blankCell(32, 28);
    // a 32x28 window over the head (scaled with the dog), from the top of the front view
    jobs.push(() => {
      const f = out.down.idle[0], s = W / DOG_W, px = f.getContext('2d').getImageData(0, 0, W, H).data;
      let top = 0; while (top < H - 1 && ![...Array(W).keys()].some(x => px[(top * W + x) * 4 + 3])) top++;
      face.getContext('2d').drawImage(f, W / 2 - 16 * s, Math.max(0, top - 2 * s), 32 * s, 28 * s, 0, 0, 32, 28);
    });
  }
  if (!PARK_DOGS.includes(id)) deriveMoves(out, jobs, cell, lazy);
  img.onload = () => { loaded = true; pending.splice(0).forEach(job => job()); };
  img.src = DOG_SHEET_DATA[id][coat ? 'coat' : 'plain'];
  // The names the game asks for
  for (const v of ['right', 'left']) {
    const s = out[v];
    lazy(s, 'bark', () => s.sprint);                       // chasing something, barking
    lazy(s, 'barkStand', () => [s.run[3], s.run[4]]);      // squaring up to the snake / tugging
    lazy(s, 'play', () => s.happy);
  }
  for (const v of ['down', 'up']) { const s = out[v]; lazy(s, 'bark', () => s.run); lazy(s, 'barkStand', () => s.idle); }
  lazy(out.up, 'sit', () => out.up.idle); // watching the TV
  return out;
}
