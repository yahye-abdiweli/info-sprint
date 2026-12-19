#!/usr/bin/env python3
"""Builds the Info sprint pages: one shared engine, one theme per game."""
import pathlib
ROOT = pathlib.Path(__file__).parent

BASE = """
*{box-sizing:border-box}
html{color-scheme:only light}
body{margin:0;min-height:100vh;-webkit-font-smoothing:antialiased}
main{max-width:860px;margin:0 auto;padding:28px 20px 60px}
.back{display:inline-block;margin-bottom:14px;text-decoration:none;font-weight:600}
h1{margin:0 0 4px;line-height:1.05}
.sub{margin:0 0 22px}
.panel{padding:20px 22px;margin-bottom:16px}
fieldset{border:0;margin:0 0 14px;padding:0}
legend{font-weight:700;margin-bottom:8px;padding:0}
#types{display:grid;gap:6px}
label{cursor:pointer;display:flex;gap:8px;align-items:flex-start;line-height:1.35}
.modes{display:flex;gap:18px;flex-wrap:wrap}
button{font:inherit;cursor:pointer}
.go{padding:12px 26px;font-weight:700;font-size:1.05rem}
#best,#best2{margin:12px 0 0}
.hud{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:12px;flex-wrap:wrap}
.hud .pill{padding:6px 14px;font-weight:700}
#time.low{animation:pulse 1s infinite}
@keyframes pulse{50%{opacity:.45}}
#quit{padding:6px 12px}
#ptitle{margin:0 0 6px}
#src{font-size:.85rem;margin:0 0 12px}
#story{line-height:1.55;margin-bottom:14px}
.tb{border-collapse:collapse;margin:10px 0}
.tb th,.tb td{padding:6px 12px;text-align:right}
.tb th:first-child,.tb td:first-child{text-align:left}
.pn{display:inline-block;font-size:.8rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin-bottom:6px}
.pq{font-size:1.1rem;line-height:1.5;margin:0 0 12px}
.ans{display:flex;gap:10px;flex-wrap:wrap}
.ans input{font:inherit;font-size:1.15rem;padding:10px 12px;width:min(280px,100%)}
.ans button{padding:10px 20px;font-weight:700}
.hint{font-size:.8rem;margin:6px 0 0}
.opts{display:grid;gap:8px}
.opt{display:flex;gap:12px;align-items:flex-start;text-align:left;padding:11px 14px;line-height:1.4}
.opt .k{font-weight:800;min-width:1.2em}
.opt:disabled{cursor:default}
.fb{margin-top:14px;padding:12px 14px;display:grid;gap:6px;line-height:1.5}
.fb button{justify-self:start;margin-top:4px;padding:7px 14px;font-weight:700}
.warn{margin:10px 0 0;font-weight:700}
.sum{display:grid;gap:8px;justify-items:start;font-size:1.1rem}
.sum button{padding:10px 18px;font-weight:700}
#log{list-style:none;padding:0;margin:14px 0 0;display:flex;gap:6px;flex-wrap:wrap;font-size:.8rem}
#log li{padding:3px 8px}
#final{font-size:2rem;margin:0}
#miss div{padding:10px 0;line-height:1.5}
#miss b{display:block}
.mh{font-weight:700}
#play,#end{display:none}
sub,sup{line-height:0}
"""

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><script>if(!/[?&]local\\b/.test(location.search))location.replace("https://claude.ai/artifact/LVCtYuyueHcfYCuBhVqR11");</script><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="darkreader-lock"><meta name="color-scheme" content="only light">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<style>{base}{theme}</style></head>
<body><main>
<a class="back" href="index.html">← All EC3613 games</a>
<header><h1>{h1}</h1><p class="sub">{sub}</p></header>
<section id="setup" class="panel">
<fieldset><legend>Mode</legend><div class="modes">
<label><input type="radio" name="mode" value="practice" checked> Practice (untimed, with a worked answer after every part)</label>
<label><input type="radio" name="mode" value="sprint"> Sprint ({mins} minutes, score = correct parts)</label></div></fieldset>
<fieldset><legend>Problem types</legend><div id="types"></div></fieldset>
<button class="go" id="start">Start</button>
<p id="best"></p>
</section>
<section id="play">
<div class="hud"><span class="pill" id="time">–</span><span class="pill">Score <b id="score">0</b></span><button id="quit">End session</button></div>
<div class="panel card"><h2 id="ptitle"></h2><p id="src"></p><div id="story"></div><div id="area"></div><ul id="log"></ul></div>
</section>
<section id="end" class="panel">
<p id="final"></p><p id="best2"></p>
<p><button class="go" id="again">Go again (Enter)</button> <button id="menu">Change settings</button></p>
<div id="miss"></div>
</section>
<p class="foot">EC3613 Economics of Information revision. Every answer cites the lecture slides (PDF page numbers) or problem set it comes from. Mock exams are deliberately left out.</p>
</main>
<script src="common.js"></script><script src="engine.js"></script><script src="{gen}"></script>
<script>Engine.init({{id:"{id}", types:{var}, sprintSecs:{secs}, autoNext:{auto}}});</script>
</body></html>
"""

THEMES = {
 "lemons": dict(title="Lemons Lab", h1="LEMONS LAB", sub="Used cars, unravelling and insurance markets · L1 & PS3",
   fonts="family=Bungee&family=Barlow:wght@400;600;700;800", gen="gen-lemons.js", var="LEMONS", secs=300, auto="false",
   css="""
body{background:#f6f0dc;color:#1c1b19;font-family:Barlow,Arial,sans-serif;font-size:17px;
 background-image:repeating-linear-gradient(90deg,#f6f0dc 0 38px,#efe6c8 38px 76px)}
h1{font-family:Bungee,Impact,sans-serif;font-size:clamp(2.4rem,7vw,4rem);color:#d7261e;text-shadow:3px 3px 0 #1c1b19;letter-spacing:.02em}
.sub{font-weight:700;text-transform:uppercase;letter-spacing:.08em}
.back{color:#1c1b19}
.panel{background:#fff;border:3px solid #1c1b19;box-shadow:6px 6px 0 #1c1b19}
.card{position:relative}
.card:before{content:"";position:absolute;top:-14px;left:24px;width:90px;height:22px;background:repeating-linear-gradient(90deg,#d7261e 0 15px,#ffd43b 15px 30px,#1d6fd8 30px 45px)}
#ptitle{font-family:Bungee,Impact,sans-serif;font-size:1.35rem}
#src,.hint{color:#5a554b}
.go,.ans button,.fb button,.sum button{background:#ffd43b;border:3px solid #1c1b19;color:#1c1b19;box-shadow:3px 3px 0 #1c1b19}
#quit,#menu{background:#fff;border:2px solid #1c1b19}
.pill{background:#1c1b19;color:#ffd43b;font-family:Bungee,sans-serif;font-weight:400}
.opt{background:#fffaf0;border:2px solid #1c1b19;color:#1c1b19}
.opt:hover:not(:disabled){background:#ffd43b}
.opt .k{color:#d7261e}
.opt.ok{background:#bdeccb}.opt.bad{background:#ffc9c4}
.ans input{border:3px solid #1c1b19;background:#fffaf0}
.fb{border:3px solid #1c1b19}.fb.good{background:#dff5e5}.fb.nope{background:#ffe3df}
.pn{background:#d7261e;color:#fff;padding:2px 8px}
.tb th,.tb td{border:2px solid #1c1b19}.tb th{background:#ffd43b}
#log li{border:2px solid #1c1b19}#log .good{background:#bdeccb}#log .nope{background:#ffc9c4}
#miss div{border-top:2px dashed #1c1b19}
.foot{font-size:.85rem;color:#5a554b}
"""),
 "signal": dict(title="Signal Ladder", h1="Signal Ladder", sub="Spence signalling, thresholds and the cost of education · L2 & PS4",
   fonts="family=Cormorant+Garamond:wght@600;700&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600;8..60,700", gen="gen-signal.js", var="SIGNAL", secs=300, auto="false",
   css="""
body{background:#f8f3e6;color:#16213e;font-family:'Source Serif 4',Georgia,serif;font-size:17px}
main{border-left:10px double #c9a227;border-right:10px double #c9a227;background:#fbf7ee;min-height:100vh}
h1{font-family:'Cormorant Garamond',Georgia,serif;font-size:clamp(2.6rem,7vw,4.2rem);color:#14213d;font-weight:700;border-bottom:2px solid #c9a227;padding-bottom:6px}
.sub{font-style:italic;color:#4b5570}
.back{color:#7d5f0e}
.panel{background:#fff;border:1px solid #d9c68f;box-shadow:0 2px 0 #c9a227}
#ptitle{font-family:'Cormorant Garamond',serif;font-size:1.7rem;color:#14213d}
#src,.hint{color:#6b6f80;font-style:italic}
.go,.ans button,.fb button,.sum button{background:#14213d;color:#f3d98b;border:0;border-radius:2px;letter-spacing:.04em}
#quit,#menu{background:transparent;border:1px solid #14213d;color:#14213d}
.pill{background:#14213d;color:#f3d98b;border-radius:2px}
.opt{background:#fbf7ee;border:1px solid #c9a227;color:#16213e;border-radius:2px}
.opt:hover:not(:disabled){background:#f3e6bd}
.opt .k{color:#9a7614;font-family:'Cormorant Garamond',serif;font-size:1.2rem}
.opt.ok{background:#d9ecd9;border-color:#2e6b3a}.opt.bad{background:#f3d6d6;border-color:#8c2f2f}
.ans input{border:1px solid #14213d;background:#fff}
.fb{border-left:4px solid #c9a227;background:#fbf4de}.fb.good{border-color:#2e6b3a}.fb.nope{border-color:#8c2f2f}
.pn{color:#9a7614}
.tb th,.tb td{border-bottom:1px solid #d9c68f}
#log li{border:1px solid #c9a227}#log .good{background:#d9ecd9}#log .nope{background:#f3d6d6}
#miss div{border-top:1px solid #d9c68f}
.foot{font-size:.85rem;color:#6b6f80;font-style:italic}
"""),
 "risk": dict(title="Risk Casino", h1="Risk Casino", sub="Lotteries, expected utility, certainty equivalents and the risk premium · L3 & PS6",
   fonts="family=Playfair+Display:wght@700;900&family=Work+Sans:wght@400;500;700", gen="gen-risk.js", var="RISK", secs=300, auto="false",
   css="""
body{background:#0e5a3a;color:#1a1a1a;font-family:'Work Sans',Arial,sans-serif;font-size:17px;
 background-image:radial-gradient(circle at 50% 0,#177a50 0,#0e5a3a 60%,#0a4029 100%)}
h1{font-family:'Playfair Display',Georgia,serif;font-weight:900;font-size:clamp(2.6rem,7vw,4.2rem);color:#f6d57a}
.sub,.back,.foot{color:#e9f3ec}
.panel{background:#fffdf6;border-radius:14px;border:2px solid #c9a24a;box-shadow:0 10px 30px rgba(0,0,0,.35)}
#ptitle{font-family:'Playfair Display',serif;font-size:1.5rem;color:#8b1d1d}
#src,.hint{color:#5d6b62}
.go,.ans button,.fb button,.sum button{background:#b3261e;color:#fff;border:2px solid #f6d57a;border-radius:999px}
#quit,#menu{background:#fffdf6;color:#0e5a3a;border:2px solid #0e5a3a;border-radius:999px}
.pill{background:#fffdf6;color:#0e5a3a;border:2px solid #f6d57a;border-radius:999px}
.opt{background:#fff;border:2px solid #d9cfa9;border-radius:10px;color:#1a1a1a}
.opt:hover:not(:disabled){border-color:#b3261e}
.opt .k{display:inline-grid;place-items:center;width:1.7em;height:1.7em;border-radius:50%;background:#1a1a1a;color:#f6d57a;font-size:.85rem}
.opt.ok{background:#dcf1e3;border-color:#0e5a3a}.opt.bad{background:#f8dad7;border-color:#b3261e}
.ans input{border:2px solid #0e5a3a;border-radius:10px}
.fb{border-radius:10px}.fb.good{background:#dcf1e3}.fb.nope{background:#f8dad7}
.pn{color:#b3261e}
.tb th,.tb td{border-bottom:1px solid #d9cfa9}
#log li{border-radius:999px;border:1px solid #c9a24a}#log .good{background:#dcf1e3}#log .nope{background:#f8dad7}
#miss div{border-top:1px solid #d9cfa9}
.foot{font-size:.85rem}
"""),
 "contract": dict(title="Contract Lab", h1="CONTRACT LAB", sub="First best, moral hazard, limited liability and incentive schemes · L2, L4–L7, PS5, PS7, PS8",
   fonts="family=Courier+Prime:wght@400;700&family=IBM+Plex+Serif:wght@400;600;700", gen="gen-contract.js", var="CONTRACT", secs=300, auto="false",
   css="""
body{background:#e9e4d8;color:#22201c;font-family:'IBM Plex Serif',Georgia,serif;font-size:17px}
h1{font-family:'Courier Prime',monospace;font-size:clamp(2.2rem,6vw,3.6rem);letter-spacing:.12em;border:4px solid #b3261e;color:#b3261e;display:inline-block;padding:4px 14px;transform:rotate(-1.5deg)}
.sub{font-family:'Courier Prime',monospace;margin-top:10px}
.back{color:#22201c;font-family:'Courier Prime',monospace}
.panel{background:#fdfbf5;border:1px solid #cfc6b0;box-shadow:0 1px 0 #cfc6b0,0 6px 14px rgba(0,0,0,.08);
 background-image:repeating-linear-gradient(#fdfbf5 0 29px,#e8eef6 29px 30px)}
#ptitle{font-family:'Courier Prime',monospace;font-size:1.35rem;text-transform:uppercase;letter-spacing:.06em}
#src,.hint{color:#6b6556;font-family:'Courier Prime',monospace}
.go,.ans button,.fb button,.sum button{background:#22201c;color:#fdfbf5;border:0;font-family:'Courier Prime',monospace;letter-spacing:.06em}
#quit,#menu{background:transparent;border:2px solid #22201c;font-family:'Courier Prime',monospace}
.pill{font-family:'Courier Prime',monospace;border:2px solid #b3261e;color:#b3261e;background:#fdfbf5}
.opt{background:#fff;border:1px solid #9d9583;color:#22201c}
.opt:hover:not(:disabled){background:#f4efe2}
.opt .k{font-family:'Courier Prime',monospace;color:#b3261e}
.opt.ok{background:#e1efdf;border-color:#2f6b37}.opt.bad{background:#f6dcd9;border-color:#b3261e}
.ans input{font-family:'Courier Prime',monospace;border:0;border-bottom:2px solid #22201c;background:transparent}
.fb{background:#fff;border:1px dashed #22201c}.fb.good b{color:#2f6b37}.fb.nope b{color:#b3261e}
.pn{font-family:'Courier Prime',monospace;color:#b3261e}
.tb{background:#fff}.tb th,.tb td{border:1px solid #9d9583;font-family:'Courier Prime',monospace}
#log li{font-family:'Courier Prime',monospace;border:1px solid #22201c}#log .good{background:#e1efdf}#log .nope{background:#f6dcd9}
#miss div{border-top:1px dashed #9d9583}
.foot{font-size:.85rem;color:#6b6556}
"""),
 "screen": dict(title="Screening Shop", h1="Screening Shop", sub="The wine monopolist: experts, novices, information rent and quality choice · L9",
   fonts="family=Fraunces:opsz,wght@9..144,600;9..144,800&family=Lora:wght@400;600;700", gen="gen-screen.js", var="SCREEN", secs=300, auto="false",
   css="""
body{background:#efe4d0;color:#2b1a1f;font-family:Lora,Georgia,serif;font-size:17px}
h1{font-family:Fraunces,Georgia,serif;font-weight:800;font-size:clamp(2.6rem,7vw,4.2rem);color:#5b1a2b;font-style:italic}
.sub{color:#6e4b3c}
.back{color:#5b1a2b}
.panel{background:#fbf6ec;border:2px solid #5b1a2b;outline:6px solid #fbf6ec;outline-offset:-12px;box-shadow:inset 0 0 0 8px #fbf6ec,inset 0 0 0 9px #b08d57}
.panel{padding:28px 30px}
#ptitle{font-family:Fraunces,serif;font-size:1.6rem;color:#5b1a2b}
#src,.hint{color:#7a6152;font-style:italic}
.go,.ans button,.fb button,.sum button{background:#5b1a2b;color:#f6e7c8;border:0;border-radius:3px}
#quit,#menu{background:transparent;border:1px solid #5b1a2b;color:#5b1a2b}
.pill{background:#5b1a2b;color:#f6e7c8;border-radius:3px}
.opt{background:#fff;border:1px solid #b08d57;color:#2b1a1f;border-radius:3px}
.opt:hover:not(:disabled){background:#f6ead2}
.opt .k{color:#5b1a2b;font-family:Fraunces,serif}
.opt.ok{background:#e3eedb;border-color:#3d6b2f}.opt.bad{background:#f4d9dc;border-color:#8c1d2f}
.ans input{border:1px solid #5b1a2b;background:#fff}
.fb{background:#f6ead2;border-top:2px solid #b08d57}.fb.good b{color:#3d6b2f}.fb.nope b{color:#8c1d2f}
.pn{color:#8a6a35}
.tb th,.tb td{border-bottom:1px solid #b08d57}
#log li{border:1px solid #b08d57}#log .good{background:#e3eedb}#log .nope{background:#f4d9dc}
#miss div{border-top:1px solid #b08d57}
.foot{font-size:.85rem;color:#7a6152}
"""),
 "concepts": dict(title="Concept Quickfire", h1="CONCEPT QUICKFIRE", sub="One tap per question. Definitions, mechanisms and the empirical studies · all lectures",
   fonts="family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Nunito+Sans:wght@400;700;800", gen="gen-concepts.js", var="CONCEPTS", secs=120, auto="true",
   css="""
body{background:#2a1366;color:#1d1530;font-family:'Nunito Sans',Arial,sans-serif;font-size:17px;
 background-image:radial-gradient(circle at 20% 10%,#4b23b0 0,transparent 40%),radial-gradient(circle at 90% 80%,#7a1f8f 0,transparent 45%)}
h1{font-family:'Bricolage Grotesque',Arial,sans-serif;font-weight:800;font-size:clamp(2.3rem,6.5vw,3.8rem);color:#ffb100;letter-spacing:-.01em}
.sub,.back,.foot{color:#efe9ff}
.panel{background:#fff;border-radius:18px;box-shadow:0 8px 0 #ff7a00}
#ptitle{font-family:'Bricolage Grotesque',sans-serif;font-size:1.05rem;text-transform:uppercase;letter-spacing:.08em;color:#5b2fd1}
#src{display:none}
.hint{color:#5d5670}
.go,.ans button,.fb button,.sum button{background:#ff7a00;color:#1d1530;border:0;border-radius:12px;font-weight:800}
#quit,#menu{background:#fff;border:2px solid #5b2fd1;color:#5b2fd1;border-radius:12px}
.pill{background:#ffb100;color:#1d1530;border-radius:12px;font-family:'Bricolage Grotesque',sans-serif}
.opt{background:#f3efff;border:2px solid #d8ccff;border-radius:12px;color:#1d1530;font-weight:700}
.opt:hover:not(:disabled){border-color:#5b2fd1}
.opt .k{background:#5b2fd1;color:#fff;border-radius:8px;padding:0 6px}
.opt.ok{background:#c9f2d6;border-color:#1f8a46}.opt.bad{background:#ffd2cc;border-color:#d1361f}
.fb{border-radius:12px}.fb.good{background:#c9f2d6}.fb.nope{background:#ffd2cc}
.pq{font-size:1.25rem;font-weight:800}
#log{display:none}
#miss div{border-top:1px solid #e5defa}
.foot{font-size:.85rem}
"""),
}

HUB = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><script>if(!/[?&]local\\b/.test(location.search))location.replace("https://claude.ai/artifact/LVCtYuyueHcfYCuBhVqR11");</script><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="darkreader-lock"><meta name="color-scheme" content="only light">
<title>Info sprint · EC3613 games</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bungee&family=Cormorant+Garamond:wght@700&family=Playfair+Display:wght@900&family=Courier+Prime:wght@700&family=Fraunces:ital,opsz,wght@1,9..144,800&family=Bricolage+Grotesque:opsz,wght@12..96,800&family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box}html{color-scheme:only light}
body{margin:0;background:#f4f1ea;color:#1b1b1b;font-family:Archivo,Arial,sans-serif}
main{max-width:1000px;margin:0 auto;padding:36px 20px 60px}
h1{font-size:clamp(2.4rem,7vw,4.4rem);margin:0;font-weight:800;letter-spacing:-.03em}
.lead{max-width:640px;line-height:1.55;margin:10px 0 28px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px}
a.t{display:block;text-decoration:none;padding:22px;min-height:170px;border-radius:6px;transition:transform .12s}
a.t:hover{transform:translateY(-3px)}
a.t h2{margin:0 0 6px;font-size:1.7rem}
a.t p{margin:0;line-height:1.45}
a.t small{display:block;margin-top:12px;font-weight:600;opacity:.85}
.lem{background:#ffd43b;color:#1c1b19;border:3px solid #1c1b19;box-shadow:5px 5px 0 #1c1b19}.lem h2{font-family:Bungee,sans-serif;color:#d7261e}
.sig{background:#fbf7ee;color:#14213d;border:2px solid #c9a227}.sig h2{font-family:'Cormorant Garamond',serif;font-size:2rem}
.rsk{background:#0e5a3a;color:#fffdf6}.rsk h2{font-family:'Playfair Display',serif;color:#f6d57a}
.con{background:#fdfbf5;color:#22201c;border:1px solid #cfc6b0;background-image:repeating-linear-gradient(#fdfbf5 0 29px,#e8eef6 29px 30px)}.con h2{font-family:'Courier Prime',monospace;color:#b3261e;letter-spacing:.08em}
.scr{background:#5b1a2b;color:#f6e7c8}.scr h2{font-family:Fraunces,serif;font-style:italic}
.qf{background:#2a1366;color:#efe9ff}.qf h2{font-family:'Bricolage Grotesque',sans-serif;color:#ffb100}
.plan{margin-top:30px;padding:18px 20px;border-left:5px solid #1b1b1b;background:#fff;line-height:1.6}
.plan b{font-weight:800}
</style></head><body><main>
<h1>Info sprint</h1>
<p class="lead">EC3613 Economics of Information. Five problem generators that give fresh numbers every time, plus a quickfire round for concepts. Each problem is split into exam-style parts (calculate, then explain), and every answer cites a lecture slide page or problem set. The mocks are left out on purpose.</p>
<div class="grid">
<a class="t lem" href="lemons.html"><h2>Lemons Lab</h2><p>Used cars, q*, unravelling, insurance adverse selection and moral hazard.</p><small>L1 · PS3</small></a>
<a class="t sig" href="signal.html"><h2>Signal Ladder</h2><p>Spence separating range, pooling wage, y* thresholds, the cost of signalling.</p><small>L2 · PS4</small></a>
<a class="t rsk" href="risk.html"><h2>Risk Casino</h2><p>EV, EU, certainty equivalent, risk premium, compound lotteries, risk attitudes.</p><small>L3 · PS6</small></a>
<a class="t con" href="contract.html"><h2>CONTRACT LAB</h2><p>First best, second-best t<sub>H</sub>/t<sub>L</sub>, risk-neutral agents, limited liability and rent, revenue tables.</p><small>L2 · L4–L7 · PS5, PS7, PS8</small></a>
<a class="t scr" href="screen.html"><h2>Screening Shop</h2><p>Wine for experts and novices: binding constraints, P<sub>H</sub>, information rent, only H vs both, quality choice.</p><small>L9</small></a>
<a class="t qf" href="concepts.html"><h2>Concept Quickfire</h2><p>Two-minute multiple-choice sprints on definitions, mechanisms and the L7 empirical studies.</p><small>All lectures</small></a>
</div>
<div class="plan"><b>How to use it:</b> do each lab in Practice mode right after the matching E-block. Once it feels easy, switch to a 5-minute Sprint and beat your best score. Finish each day with a 2-minute Concept Quickfire. Redo every miss on paper.</div>
</main></body></html>
"""

for key, t in THEMES.items():
    html = PAGE.format(title=t["title"] + " · EC3613", fonts=t["fonts"], base=BASE, theme=t["css"], h1=t["h1"], sub=t["sub"],
                       mins=t["secs"] // 60, gen=t["gen"], id=key, var=t["var"], secs=t["secs"], auto=t["auto"])
    (ROOT / f"{key if key != 'screen' else 'screen'}.html").write_text(html)
(ROOT / "index.html").write_text(HUB)
(ROOT / ".nojekyll").write_text("")
(ROOT / "README.md").write_text("# Info sprint\n\nEC3613 Economics of Information revision games: procedurally generated, exam-style problems with slide citations.\n\nLive: https://yahye-abdiweli.github.io/info-sprint/\n")
print("built", ", ".join(THEMES))
