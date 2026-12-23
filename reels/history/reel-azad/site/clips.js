window.CLIPS = {};
['01','02','03','05','07','09','12','14','15','17','22','09r'].forEach(function (n) { window.CLIPS['s' + n] = 'clips/shot' + n + '.webm'; });
// clip order follows the story (court, jail, bench, student/paper, village, tricolour, students, diya, park bench, marigold, park building, courtroom echo).
// Every clip plays forward at 1x from its own start, never scaled or reversed; cuts land on group starts, else 5.9 s after the clip began.
window.PLAN = function (b, WS, G, DUR) {
  var order = ['s01','s02','s03','s07','s05','s14','s09r','s17','s09','s12','s15','s22'];
  var OFF = { s22: 1.7 }, MAXD = { s22: 4.3 };   // safe windows from the clip-gate audit (s22 morphs before 1.7 s); s09r = shot 09 reversed + mirrored, an empty path replacing the students clip
  var cuts = G.slice(1).map(function (g) { return g.start - .12; }), out = [], t = 0, tl = DUR - MAXD.s22;
  order.forEach(function (n, i) {
    var left = order.length - i - 1, mx = MAXD[n] || 5.9, end;
    if (left === 0) { out.push([n, tl, DUR + 1, OFF[n] || 0]); return; }
    var cand = cuts.filter(function (c) { return c > t + 2.4 && c <= t + mx; }); end = cand.length ? cand[cand.length - 1] : t + mx;
    var rest = left - 1; if (tl - end > rest * 5.9) end = Math.min(t + mx, end + 1);
    if (left === 1) end = tl;   // the clip before the echo must reach it
    out.push([n, t, end, OFF[n] || 0]); t = end; });
  return out;
};
