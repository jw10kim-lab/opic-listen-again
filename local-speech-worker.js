import {synthesize} from './speech/picovox-2.0.5/lib/index.js';

self.onmessage = async ({data: {sentences, style}}) => {
  // The bundled voices use American pronunciation, including when a British MP3 is missing.
  const voice = style === 'female' ? 'female' : 'male';
  try {
    const tracks = [];
    for (const sentence of sentences) {
      const track = await synthesize(sentence, {voice});
      if (!track.samples.length) throw new Error('Empty device audio');
      tracks.push(track);
    }
    self.postMessage(tracks, tracks.map(track => track.samples.buffer));
  } catch {
    self.postMessage(null);
  }
};
