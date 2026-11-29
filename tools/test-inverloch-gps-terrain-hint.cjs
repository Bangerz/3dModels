const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { test } = require("node:test");
const { runInNewContext } = require("node:vm");

for (const host of ["app.html", "beta/app.html"]) {
  const source = readFileSync(join(__dirname, "..", host), "utf8");
  const begin = source.indexOf("    G.frame = force =>");
  const end = source.indexOf("    G.dispose =", begin);
  assert.ok(begin >= 0 && end > begin);
  const frame = source.slice(begin, end);

  function fixture({kind = "car", x = 0, z = 12, speed = 20, heading = 0, active = true, town = "inv",
      renderer = true, pts = [0, 0, 0, 30, 0, 30, 90, 30]} = {}) {
    const hints = [], ride = {kind, x, z, speed, heading};
    const at = [0];
    for (let i = 2; i < pts.length; i += 2) at.push(at.at(-1) + Math.hypot(pts[i]-pts[i-2], pts[i+1]-pts[i-1]));
    const route = {pts, at, i: 0, turns: [], car: active, dest: {x: pts.at(-2), z: pts.at(-1), label: "End"}};
    const ctx = {G: {}, route, cfg: {place: town}, F: {yaw: 0}, hudT: 0, rerouteT: 0, offT: 0,
      dead: false, performance: {now: () => 500}, here: () => [x, z], fmt: String,
      cb: {}, cs: {}, arr: {style: {}}, pinTick() {}, goShow() {}, toast() {},
      T: {car: {in: active, where: () => ride}, pair: {cur: renderer ? {setDrivingRouteHint: (x,z) => hints.push([x,z])} : {}}}};
    runInNewContext(frame, ctx);
    ctx.G.frame(true);
    assert.ok(ctx.cb.textContent);
    return hints;
  }

  test(host + " sends the speed-scaled point along a GPS bend to the active renderer", () => {
    assert.deepEqual(fixture({speed: 5}), [[0, 21]]);
    assert.deepEqual(fixture(), [[18, 30]]);
    assert.deepEqual(fixture({speed: 1000, pts: [0, 0, 0, 30, 900, 30]}), [[432, 30]]);
    assert.deepEqual(fixture({speed: 1000}), [[90, 30]]);
  });

  test(host + " keeps normal GPS running when the optional hint is unavailable or inapplicable", () => {
    for (const options of [{renderer:false}, {town:"moo"}, {speed:0}, {speed:-10}, {active:false},
      {kind:"plane"}, {heading:Math.PI}, {x:-24}]) assert.deepEqual(fixture(options), []);
  });
}
