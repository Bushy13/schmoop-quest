# Writes the Sprite Fusion job files for one new dog and prints their names, in the order to run them.
#   python3 make_jobs.py <dog> A      phase A: everything made from the approved side sprite
#   python3 make_jobs.py <dog> B      phase B: things made from phase A's outputs (walks from the
#                                     front/back stills, the happy sit loop from the end of sitDown)
#   python3 make_jobs.py <dog> coatA  the raincoat still (an edit of the side sprite)
#   python3 make_jobs.py <dog> coatB  the raincoat set, made from that still and its directions
# Outputs go to newdogs/<dog>/<job>/ (out_01.png is the animation strip, 8 or 16 frames side by side).
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SIDE = {'merlin': 'preview_merlin/out_00.png', 'bean': 'preview_bean/out_00.png',
        'sparkles': 'sparkles_edit1/out_00.png', 'dashy': 'preview_dashy/out_07.png'}
DIR_S, DIR_N = 'out_01.png', 'out_06.png'   # direction-set order: E, S, W, SE, SW, NE, N, NW
LOOP = ' Side view facing right. Big, clear, lively movement.'  # ("stays in place / same position" froze the dog)
SIDE_ANIMS = {
    'run':      (8,  'The dog runs happily in a bouncy run cycle, legs moving fully, tail wagging, ears bouncing.'),
    'sprint':   (8,  'The dog breaks into a flat-out gallop: a fast running cycle with the body stretching long and bunching up, front legs reaching far forward and back legs kicking far back, ears flying back.'),
    'sniff':    (8,  'The dog lowers its head all the way down until its nose touches the ground, then sniffs along the ground with its nose down, head moving side to side, walking forward slowly.'),
    'nervous':  (8,  'The dog gets scared: it crouches down low, tucks its tail between its legs, flattens its ears back, then trembles and looks around nervously while staying crouched.'),
    'squat':    (16, 'The dog bends its back legs and squats right down low with its rump near the ground and tail raised, as if doing a poo, holds the squat, then stands back up.'),
    'sitDown':  (8,  'The dog sits right down on its haunches, back legs folded under it and front legs straight, then happily wags its tail.'),
    'slow':     (8,  'The dog lowers its whole body until its belly is close to the ground and creeps forward slowly with bent legs, sneaking and stalking carefully.'),
    'tug':      (16, 'A red rope toy appears in the dog\'s mouth and the dog plays tug of war: leaning back and pulling hard on the rope, shaking its head, braced on its legs.'),
    'shake':    (16, 'A red rope toy appears in the dog\'s mouth and the dog shakes it violently, whipping its head from side to side.'),
    'dig':      (8,  'The dog lowers its head and digs a hole in the ground, front paws scraping fast and flinging dirt behind it.'),
    'roll':     (8,  'The dog lies down and rolls right over onto its back, belly up with all four legs in the air, wriggling happily.'),
    'stand':    (8,  'The dog rears up and stands tall on its hind legs with its front paws raised high, sniffing the air curiously.'),
    'shakeWet': (8,  'The soaking wet dog does a violent full-body wet-dog shake: its body twists hard left and right, its head and ears flap wildly, its fur flies out in all directions and lots of blue water droplets spray off it all around.'),
    'woof':     (8,  'The dog barks loudly again and again: mouth opening wide and closing, head jerking up with each bark, front feet bracing.'),
}
# Moves that need a starting pose drawn first (animate won't add a prop or make a big pose change):
# phase A edits the pose from the side sprite, phase B animates from it
POSES = {
    'carry': ('The same dog, same art style, outline, colours and size, side view facing right, standing, now holding a '
              'brown wooden stick crosswise in its mouth, the stick sticking out on both sides of its jaws.',
              'The dog trots along proudly carrying the stick in its mouth, legs moving in a lively trotting cycle, tail wagging. The stick stays in its mouth.'),
    'drink': ('The same dog, same art style, outline, colours and size, side view facing right, standing with its head lowered '
              'all the way down so its mouth is at the ground, drinking, tongue out.',
              'The dog laps up water from the ground with its tongue, head down, its head bobbing gently with each lap.'),
}
# Per-dog wording (the user's notes): Dashy takes very small, quick steps
STEPS = {'dashy': ' Her steps are very small and very quick: short little legs pattering rapidly in tiny steps, a quick scurrying gait.'}
COAT = (' The dog is now wearing a bright yellow hooded raincoat that covers its back, chest and body, '
        'with the hood down, its legs, head and tail showing.')

ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))  # the project folder
def job(name, body):
    # input files are written relative to the project folder (run the jobs from there), so no
    # job file carries this Mac's folder names
    for i in body.get('inputs', []):
        if os.path.isabs(i.get('file', '')): i['file'] = os.path.relpath(i['file'], ROOT)
    path = os.path.join(HERE, 'jobs', name + '.json')
    json.dump(body, open(path, 'w'), indent=1)
    print(name)

def anim(dog, name, src, frames, prompt):
    job(f'{dog}_{name}', {'operation': 'animate', 'prompt': prompt, 'output_frames': frames,
                          'inputs': [{'file': src}], 'tags': ['schmoop', 'newdogs', dog, name]})

def strip_frame(strip_path, frames, index, out_path):
    """Cuts one frame out of an animation strip (for a pose to start the next animation from)."""
    sys.path.insert(0, os.path.join(HERE, '..', '..'))
    from pngio import read, write
    W, H, px = read(strip_path)
    fw = W // frames
    write(out_path, [row[index * fw:(index + 1) * fw] for row in px])
    return out_path

if __name__ == '__main__':
    dog, phase = sys.argv[1], sys.argv[2]
    side = os.path.join(HERE, SIDE[dog])
    D = os.path.join(HERE, dog)
    if phase == 'A':
        if not os.path.exists(os.path.join(D, 'dirs')):
            job(f'{dog}_dirs', {'operation': 'direction-set', 'inputs': [{'file': side}], 'tags': ['schmoop', 'newdogs', dog, 'dirs']})
        for name, (frames, prompt) in SIDE_ANIMS.items():
            if dog in STEPS and name == 'run':
                prompt = prompt.replace('legs moving fully, ', '') + STEPS[dog]
            elif dog in STEPS and name == 'sprint':
                prompt = ('The dog runs flat out as fast as she can, low and determined, ears back, her short legs a blur of tiny, '
                          'very rapid steps, a fast scurrying dash.')
            anim(dog, name, side, frames, prompt + LOOP)
        for name, (pose, _) in POSES.items():
            job(f'{dog}_{name}Pose', {'operation': 'edit', 'inputs': [{'file': side}], 'tags': ['schmoop', 'newdogs', dog, name + 'Pose'], 'prompt': pose})
        job(f'{dog}_sleep', {'operation': 'edit', 'inputs': [{'file': side}], 'tags': ['schmoop', 'newdogs', dog, 'sleep'],
                             'prompt': 'The same dog, same art style, outline and colours, now curled up fast asleep on the ground, '
                                       'lying down in a cosy curl with its tail wrapped round, eyes closed, side view.'})
    elif phase in ('fix4a', 'fix4b', 'fix4c'):
        # Round 4 (2026-12-12): proper sprints for Bean and Merlin, a better sneak, and the raincoat on
        # every move for Bean and Sparkles. Runs as: fix4a (3 test jobs), fix4b (from stills), fix4c
        # (from fix4b's poses). The new strips go in folders ending in 2 (sprint2, coat_sprint2, slow2).
        SPRINT2 = ('The dog gallops at full speed in a smooth, looping gallop cycle. Every frame shows a different stage of the stride: '
                   'legs gathered under the body, then front legs reaching far forward while the back legs push far back, then '
                   'gathered again. The body stretches long and bunches up, ears flap back, tail streams out.')
        SLOW2 = ('The dog sneaks forward low to the ground, belly almost touching it, stepping slowly and carefully with bent legs '
                 'in a clear walking cycle: each frame a different leg position, one paw lifting and placing at a time.')
        ce = lambda d: os.path.join(HERE, d, 'coatE', 'out_00.png')
        if phase == 'fix4a':
            for d, src, name, prompt in (('bean', side, 'sprint2', SPRINT2), ('bean', ce('bean'), 'coat_sprint2', SPRINT2 + COAT),
                                         ('merlin', os.path.join(HERE, SIDE['merlin']), 'sprint2', SPRINT2)):
                if d == dog: anim(dog, name, src, 8, prompt + LOOP)
        elif phase == 'fix4b':
            if dog in ('bean', 'sparkles'):
                for name, (pose, _) in POSES.items():
                    job(f'{dog}_coat_{name}Pose', {'operation': 'edit', 'inputs': [{'file': ce(dog)}], 'tags': ['schmoop', 'newdogs', dog, 'coat_' + name + 'Pose'],
                                                  'prompt': pose.replace('standing,', 'wearing its bright yellow hooded raincoat (hood down), standing,')})
                for name in ('sniff', 'sitDown', 'slow', 'woof', 'dig', 'nervous', 'tug', 'shake', 'shakeWet', 'roll', 'stand'):
                    frames, prompt = SIDE_ANIMS[name]
                    anim(dog, 'coat_' + name, ce(dog), frames, prompt + COAT + LOOP)
            if dog in ('bean', 'merlin'):
                anim(dog, 'slow2', os.path.join(HERE, SIDE[dog]), 8, SLOW2 + LOOP)
        elif phase == 'fix4c' and dog in ('bean', 'sparkles'):
            for name, (_, move) in POSES.items():
                anim(dog, 'coat_' + name, os.path.join(D, 'coat_' + name + 'Pose', 'out_00.png'), 8, move + COAT + LOOP)
            sat = strip_frame(os.path.join(D, 'coat_sitDown', 'out_01.png'), 8, 7, os.path.join(D, 'coat_sit_pose.png'))
            anim(dog, 'coat_happy', sat, 8, 'The dog sits happily, panting with its tongue out and mouth open, wagging its tail.' + COAT + LOOP)
    elif phase == 'B':
        anim(dog, 'walkS', os.path.join(D, 'dirs', DIR_S), 8, 'The dog walks toward the camera in a natural walk cycle, legs stepping, head bobbing gently.' + STEPS.get(dog, '') + ' Front view, stays in place (looping), same size.')
        anim(dog, 'walkN', os.path.join(D, 'dirs', DIR_N), 8, 'The dog walks away from the camera in a natural walk cycle, legs stepping, tail swaying.' + STEPS.get(dog, '') + ' Back view, stays in place (looping), same size.')
        for name, (_, move) in POSES.items():
            anim(dog, name, os.path.join(D, name + 'Pose', 'out_00.png'), 8, move + ' Side view facing right. Big, clear, lively movement.')
        sat = strip_frame(os.path.join(D, 'sitDown', 'out_01.png'), 8, 7, os.path.join(D, 'sit_pose.png'))
        anim(dog, 'happy', sat, 8, 'The dog sits happily, panting with its tongue out and mouth open, wagging its tail.' + LOOP)
    elif phase == 'coatA':
        job(f'{dog}_coatE', {'operation': 'edit', 'inputs': [{'file': side}], 'tags': ['schmoop', 'newdogs', dog, 'coatE'],
                             'prompt': 'Keep this exact dog, same pose, size, side view facing right, outline and art style.' + COAT})
    elif phase == 'coatB':
        ce = os.path.join(D, 'coatE', 'out_00.png')
        job(f'{dog}_coatDirs', {'operation': 'direction-set', 'inputs': [{'file': ce}], 'tags': ['schmoop', 'newdogs', dog, 'coatDirs']})
        for name in ('run', 'sprint', 'squat'):
            frames, prompt = SIDE_ANIMS[name]
            anim(dog, 'coat_' + name, ce, frames, prompt + COAT + LOOP)
    elif phase == 'coatC':
        cd = os.path.join(D, 'coatDirs')
        anim(dog, 'coat_walkS', os.path.join(cd, DIR_S), 8, 'The dog in its yellow raincoat walks toward the camera in a natural walk cycle. Front view, stays in place (looping), same size.')
        anim(dog, 'coat_walkN', os.path.join(cd, DIR_N), 8, 'The dog in its yellow raincoat walks away from the camera in a natural walk cycle. Back view, stays in place (looping), same size.')
