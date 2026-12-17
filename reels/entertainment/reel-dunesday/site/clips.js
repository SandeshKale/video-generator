// Clip slots. SWAP holds the re-rolled replacement for a slot (null = keep the shipped clip). To swap: tools/swap_clip.sh <NN> <new.mp4>, which writes
// site/clips/swap/shotNN.webm (VP9, 1080 wide, audio dropped) and sets SWAP['NN'] below. OWED = slots whose current clip is a flagged placeholder.
window.SWAP = { '07': null, '17': null };
window.OWED = { '07': 'midnight queue reads Western-looking, phone in a popcorn tub (re-roll prompt in qa/reroll-prompts.md)', '17': 'throne room clip is soft (500 px source); needs a sharper 9:16 re-roll (qa/reroll-prompts.md)' };
window.CLIPS = {};
['01','02','03','05','07','09','12','14','15','17','20','22'].forEach(function (n) { window.CLIPS['s' + n] = window.SWAP[n] || 'clips/shot' + n + '.webm'; });
