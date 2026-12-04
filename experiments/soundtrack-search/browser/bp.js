import * as tf from "@tensorflow/tfjs";
import { BasicPitch, outputToNotesPoly, noteFramesToTime } from "@spotify/basic-pitch";
window.tf = tf;
window.transcribe = async (arrayBuf, backend) => {
  await tf.setBackend(backend); await tf.ready();
  const t0 = performance.now();
  const stereo = await new AudioContext({ sampleRate: 22050 }).decodeAudioData(arrayBuf);
  const off = new OfflineAudioContext(1, stereo.length, 22050);       // mix down to mono
  const src = off.createBufferSource(); src.buffer = stereo; src.connect(off.destination); src.start();
  const buf = await off.startRendering();
  const t1 = performance.now();
  const bp = new BasicPitch(tf.loadGraphModel("model/model.json"));
  const frames = [], onsets = [], contours = [];
  await bp.evaluateModel(buf, (f, o, c) => { frames.push(...f); onsets.push(...o); contours.push(...c); }, () => {});
  const t2 = performance.now();
  const notes = noteFramesToTime(outputToNotesPoly(frames, onsets, 0.5, 0.3, 11));
  return { backend: tf.getBackend(), decodeMs: Math.round(t1 - t0), modelMs: Math.round(t2 - t1), seconds: buf.duration,
           notes: notes.map(n => ({ s: n.startTimeSeconds, e: n.startTimeSeconds + n.durationSeconds, m: n.pitchMidi, v: n.amplitude })) };
};
