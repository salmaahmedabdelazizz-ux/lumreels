// Uses the LumReels audio engine (synth music + SFX, -14 LUFS) to score the silent render.
import { addAudio } from '../../../engine/audio/mix.mjs';
const out = '../../02_posts/reel-bilhana';
const r = await addAudio('.', `${out}/lamma-bilhana-reel-silent.mp4`, `${out}/lamma-bilhana-reel.mp4`,
  { workDir: '/tmp/claude-0/s/820620617205/scratchpad/bh-audio', seedKey: 'lamma-bilhana' });
console.log(JSON.stringify({ lufs: r.lufs, tp: r.truePeak, warnings: r.warnings }));
