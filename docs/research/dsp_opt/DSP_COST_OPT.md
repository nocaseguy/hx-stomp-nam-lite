# dsp_cost on the optimised image: all 731 menu models, measured on the HX Stomp

Run 2026-11-20..21 (paused once, resumed), `tools/stock_cost_peak.py --menu` on `build/poly/opt_prof.l6ia` (the optimised firmware on stock + Kit Prof + Kit Noise, from RAM). 731 models, 5110 points measured (5112 written). Base chain (Kit Noise + Kit Prof) 136 times, after every boot. Table written by `tools/opt_cost_report.py`.

Each model: white noise at -12 dB in, factory knobs with and without signal, then up to 7 knob corners (all max, all min, bools both ways, seeded random corners) where its Entry 3 layout matches. Worst = max over the points of max(load-word delta, non-transient Kit Prof peak delta) in cycles a 16-sample block (150,900 a block).

Cost unit: **13.29 cycles** (the median of worst cycles / Line 6 cost over the 263 models of the stock run of 2026-11-01, measured the same way on the stock image). Implied = ceil(worst / unit). 'Lower only' = min(Line 6, implied); kept at Line 6 when the change is 25 units or less, or when the knobs could not be swept (factory knobs only: a lower bound).

**Nothing is written into an image yet.**

## Read before using these numbers

- **92 models measure above their Line 6 cost** even on the optimised code. Of the 32 of them the stock
  run also measured, 23 were above it on stock too: Line 6 under-costs them, the rewrites did not cause
  it. The other 9 sit within a few hundred cycles of their cost (noise or drift between runs three
  weeks apart). "Lower only" leaves all 92 at Line 6's cost, which is what the unit does today.
- **Cabs (87) stay at Line 6's cost** in "lower only": they place with factory knobs only (no Entry 3
  layout matched), so their reading is a lower bound. Their worst cycles did not change (-1.2 %).
- **Send/return 250**: two of its six points ("max, bools off", "random 1") give no Kit Prof frames,
  twice; most likely the send takes the signal out of the chain at those settings. Four points measured.
- **Preamp 487**: one point read nothing in the run and was measured again (ok).
- **Not covered**: one block at a time, a whole preset written each time. Knob turns while playing,
  model switches and several blocks together (stage 3: play the worst sets the new costs admit) are
  not measured yet. Do not write these costs into an image before that.
- Raw measurements: `research/opt_cost_peak_raw.json`; per-model summary `research/opt_cost_summary.json`.

## Summary

| Category | Models | Line 6 cost (sum) | Implied (sum) | Lower only (sum) | Models lowered | Models above Line 6 |
|---|---:|---:|---:|---:|---:|---:|
| amp | 111 | 265,027 | 235,618 | 235,507 | 107 | 1 |
| preamp | 112 | 173,768 | 158,826 | 157,242 | 86 | 10 |
| distortion | 105 | 113,254 | 91,381 | 91,225 | 94 | 3 |
| dynamics | 30 | 16,573 | 14,819 | 14,529 | 17 | 5 |
| eq | 16 | 5,035 | 3,686 | 3,678 | 14 | 1 |
| modulation | 79 | 49,634 | 45,721 | 44,062 | 58 | 14 |
| delay | 67 | 55,690 | 52,943 | 51,136 | 39 | 16 |
| reverb | 38 | 49,611 | 48,287 | 47,382 | 17 | 12 |
| pitch | 36 | 38,209 | 37,080 | 35,195 | 20 | 12 |
| filter | 19 | 8,747 | 7,683 | 7,390 | 15 | 3 |
| wah | 22 | 5,184 | 4,752 | 4,048 | 15 | 6 |
| cab | 87 | 41,020 | 36,780 | 41,020 | 0 | 5 |
| volume | 7 | 829 | 909 | 619 | 1 | 4 |
| send/return | 2 | 280 | 176 | 219 | 1 | 0 |
| **all** | **731** | **822,861** | **738,661** | **733,252** | **484** | **92** |

## Against the stock run (the 263 models it measured, worst > 500 cycles)

| Category | Models | Median worst saved |
|---|---:|---:|
| amp | 44 | 20.4% |
| preamp | 2 | 19.1% |
| distortion | 36 | 16.4% |
| dynamics | 14 | 4.2% |
| eq | 7 | 11.4% |
| modulation | 31 | 11.0% |
| delay | 32 | 10.2% |
| reverb | 27 | 11.7% |
| pitch | 8 | 13.8% |
| filter | 5 | 20.1% |
| wah | 8 | 22.1% |
| cab | 46 | -1.2% |
| volume | 3 | 1.6% |
| **all** | **263** | **13.1%** |

The two runs are three weeks apart; small models sit near the noise (~300 cycles). The base chain itself is lighter on the optimised image (noise-on Kit Prof peak median 12,738 cycles here, 14.3-15.3k on stock), a saving every preset gets that no per-model cost carries.

## Every model

Worst point: the knob setting that gave the worst case. Points: measured / written.

| Cat | ID | Menu name | Variant | Line 6 | Stock worst | New worst | Implied | Lower only | Worst point | Points | Note |
|---|---:|---|---|---:|---:|---:|---:|---:|---|---|---|
| amp | 681 | PV VitriolCrunch | guitar | 3700 |  | 42683 | 3212 | 3212 | max, bools off | 7/7 |  |
| amp | 682 | PV Vitriol Lead | guitar | 3700 | 53503 | 44469 | 3346 | 3346 | random 2 | 7/7 |  |
| amp | 823 | EV Panama Red | guitar | 3700 | 53764 | 42955 | 3232 | 3232 | max, bools off | 7/7 |  |
| amp | 762 | Line 6 Elmsley | guitar | 3100 | 46706 | 35635 | 2682 | 2682 | factory, no signal | 7/7 |  |
| amp | 764 | PV Vitriol Clean | guitar | 3100 |  | 36604 | 2755 | 2755 | random 2 | 7/7 |  |
| amp | 778 | Grammatico GSG | guitar | 3100 | 45905 | 36195 | 2724 | 2724 | min, bools off | 9/9 |  |
| amp | 16 | Brit Plexi Jump | guitar | 3092 | 46175 | 37266 | 2804 | 2804 | factory, no signal | 7/7 |  |
| amp | 599 | Das Benzin Lead | guitar | 3000 |  | 31643 | 2381 | 2381 | max, bools off | 7/7 |  |
| amp | 825 | EV Panama Blue | guitar | 3000 | 43466 | 34818 | 2620 | 2620 | factory, no signal | 7/7 |  |
| amp | 480 | Brit Trem Jump | guitar | 2940 |  | 36272 | 2730 | 2730 | factory, no signal | 7/7 |  |
| amp | 533 | GrammaticoLG Brt | guitar | 2925 |  | 27308 | 2055 | 2055 | factory, no signal | 7/7 |  |
| amp | 534 | GrammaticoLG Jmp | guitar | 2925 |  | 33015 | 2484 | 2484 | factory, no signal | 7/7 |  |
| amp | 535 | GrammaticoLG Nrm | guitar | 2925 |  | 28844 | 2171 | 2171 | random 3 | 7/7 |  |
| amp | 545 | Revv Gen Red | guitar | 2900 |  | 33088 | 2490 | 2490 | factory, no signal | 7/7 |  |
| amp | 561 | Revv Gen Purple | guitar | 2900 |  | 32253 | 2427 | 2427 | factory, no signal | 7/7 |  |
| amp | 821 | German Xtra Red | guitar | 2900 | 41765 | 35012 | 2635 | 2635 | random 1 | 9/9 |  |
| amp | 618 | Mandarin Rocker | guitar | 2875 | 40341 | 31842 | 2396 | 2396 | random 3 | 7/7 |  |
| amp | 34 | Solo Lead OD | guitar | 2856 |  | 35454 | 2668 | 2668 | min, bools off | 7/7 |  |
| amp | 667 | Moo)))n Jump | guitar | 2850 | 43390 | 32306 | 2431 | 2431 | random 1 | 7/7 |  |
| amp | 22 | German Mahadeva | guitar | 2827 | 42088 | 33092 | 2490 | 2490 | factory | 7/7 |  |
| amp | 500 | Placater Dirty | guitar | 2800 | 42218 | 33940 | 2554 | 2554 | random 1 | 9/9 |  |
| amp | 502 | Cali Texas Ch 2 | guitar | 2800 |  | 32516 | 2447 | 2447 | factory, no signal | 7/7 |  |
| amp | 539 | Fullerton Brt | guitar | 2800 |  | 26197 | 1972 | 1972 | factory, no signal | 7/7 |  |
| amp | 540 | Fullerton Jump | guitar | 2800 |  | 32052 | 2412 | 2412 | factory, no signal | 7/7 |  |
| amp | 541 | Fullerton Nrm | guitar | 2800 |  | 26193 | 1971 | 1971 | factory, no signal | 7/7 |  |
| amp | 787 | Brit 2203 | guitar | 2800 | 40331 | 31294 | 2355 | 2355 | factory | 9/9 |  |
| amp | 15 | Brit Plexi Brt | guitar | 2760 | 41289 | 33369 | 2511 | 2511 | max, bools off | 7/7 |  |
| amp | 312 | Cali IV Lead | guitar | 2750 |  | 36281 | 2730 | 2750 | factory, no signal | 7/7 |  |
| amp | 17 | Brit Plexi Nrm | guitar | 2704 | 42314 | 32694 | 2460 | 2460 | random 1 | 7/7 |  |
| amp | 669 | Line 6 Oblivion | guitar | 2700 |  | 32797 | 2468 | 2468 | random 3 | 9/9 |  |
| amp | 819 | German Xtra Blue | guitar | 2700 | 39981 | 31105 | 2341 | 2341 | random 1 | 9/9 |  |
| amp | 308 | Matchstick Jump | guitar | 2690 |  | 33953 | 2555 | 2555 | factory, no signal | 7/7 |  |
| amp | 18 | Cali Rectifire | guitar | 2672 | 41225 | 34515 | 2597 | 2597 | factory, no signal | 7/7 |  |
| amp | 5 | Ampeg SVT Nrm | bass | 2667 | 39909 | 34711 | 2612 | 2612 | random 3 | 7/7 |  |
| amp | 4 | Ampeg SVT Brt | bass | 2660 |  | 32327 | 2433 | 2433 | factory, no signal | 7/7 |  |
| amp | 10 | Brit 2204 | guitar | 2656 |  | 32836 | 2471 | 2471 | factory, no signal | 7/7 |  |
| amp | 478 | Brit Trem Nrm | guitar | 2650 |  | 31207 | 2348 | 2348 | max, bools off | 7/7 |  |
| amp | 479 | Brit Trem Brt | guitar | 2650 |  | 30918 | 2327 | 2327 | random 2 | 7/7 |  |
| amp | 663 | Moo)))n Nrm | guitar | 2650 |  | 31692 | 2385 | 2385 | random 2 | 7/7 |  |
| amp | 665 | Moo)))n Brt | guitar | 2650 |  | 30169 | 2270 | 2270 | factory, no signal | 7/7 |  |
| amp | 44 | WhoWatt 100 | guitar | 2629 |  | 31251 | 2352 | 2352 | factory, no signal | 7/7 |  |
| amp | 23 | German Ubersonic | guitar | 2623 |  | 31884 | 2399 | 2399 | max, bools off | 7/7 |  |
| amp | 397 | Voltage Queen | guitar | 2610 |  | 32065 | 2413 | 2413 | min, bools off | 7/7 |  |
| amp | 30 | Mandarin 80 | guitar | 2608 |  | 32020 | 2410 | 2410 | max, bools off | 7/7 |  |
| amp | 313 | Cali IV Rhythm 1 | guitar | 2600 |  | 30002 | 2258 | 2258 | random 2 | 7/7 |  |
| amp | 314 | Cali IV Rhythm 2 | guitar | 2600 |  | 30037 | 2260 | 2260 | random 1 | 7/7 |  |
| amp | 31 | PV Panama | guitar | 2593 | 38181 | 30920 | 2327 | 2327 | factory, no signal | 7/7 |  |
| amp | 336 | Archetype Lead | guitar | 2550 | 39131 | 31565 | 2375 | 2375 | factory, no signal | 7/7 |  |
| amp | 484 | Cartographer | guitar | 2550 | 41175 | 31285 | 2354 | 2354 | factory, no signal | 9/9 |  |
| amp | 671 | Line 6 Voltage | guitar | 2550 |  | 29238 | 2200 | 2200 | min, bools on | 9/9 |  |
| amp | 32 | Solo Lead Clean | guitar | 2538 |  | 30144 | 2268 | 2268 | factory, no signal | 7/7 |  |
| amp | 33 | Solo Lead Crunch | guitar | 2538 |  | 32122 | 2417 | 2417 | factory | 7/7 |  |
| amp | 36 | Stone Age 185 | guitar | 2534 |  | 30144 | 2268 | 2268 | random 1 | 7/7 |  |
| amp | 384 | Derailed Ingrid | guitar | 2525 | 37119 | 29830 | 2245 | 2245 | factory, no signal | 7/7 |  |
| amp | 40 | US Deluxe Vib | guitar | 2521 |  | 30040 | 2261 | 2261 | factory, no signal | 7/7 |  |
| amp | 29 | Mail Order Twin | guitar | 2501 |  | 30862 | 2322 | 2322 | factory, no signal | 7/7 |  |
| amp | 9 | ANGL Meteor | guitar | 2500 |  | 32703 | 2461 | 2461 | factory, no signal | 9/9 |  |
| amp | 514 | Cali Texas Ch 1 | guitar | 2500 | 36032 | 30395 | 2287 | 2287 | factory, no signal | 7/7 |  |
| amp | 591 | US Princess | guitar | 2500 | 35990 | 28017 | 2108 | 2108 | factory, no signal | 7/7 |  |
| amp | 601 | Das Benzin Mega | guitar | 2500 | 37037 | 28230 | 2124 | 2124 | factory, no signal | 7/7 |  |
| amp | 784 | US Dripman Nrm | guitar | 2500 | 38119 | 28012 | 2108 | 2108 | factory, no signal | 9/9 |  |
| amp | 817 | US Super Vib | guitar | 2500 | 34937 | 29173 | 2195 | 2195 | random 2 | 9/9 |  |
| amp | 42 | US Double Vib | guitar | 2499 | 36724 | 30540 | 2298 | 2298 | random 3 | 7/7 |  |
| amp | 13 | Brit P75 Brt | guitar | 2438 |  | 29176 | 2196 | 2196 | min, bools off | 7/7 |  |
| amp | 14 | Brit P75 Nrm | guitar | 2438 |  | 29585 | 2226 | 2226 | random 3 | 7/7 |  |
| amp | 11 | Brit J45 Brt | guitar | 2428 | 37095 | 28811 | 2168 | 2168 | random 3 | 7/7 |  |
| amp | 12 | Brit J45 Nrm | guitar | 2428 | 35794 | 28554 | 2149 | 2149 | random 3 | 7/7 |  |
| amp | 673 | Line6 Aristocrat | guitar | 2350 |  | 26823 | 2019 | 2019 | max, bools off | 9/9 |  |
| amp | 38 | Tweed Blues Nrm | guitar | 2326 |  | 27244 | 2050 | 2050 | random 3 | 7/7 |  |
| amp | 37 | Tweed Blues Brt | guitar | 2324 |  | 28315 | 2131 | 2131 | factory, no signal | 7/7 |  |
| amp | 41 | US Double Nrm | guitar | 2324 | 34087 | 27219 | 2048 | 2048 | random 3 | 7/7 |  |
| amp | 335 | Archetype Clean | guitar | 2305 | 35230 | 27952 | 2104 | 2104 | max, bools on | 9/9 |  |
| amp | 26 | Line 6 Doom | guitar | 2290 |  | 29806 | 2243 | 2243 | random 3 | 7/7 |  |
| amp | 21 | Essex A30 | guitar | 2274 | 35771 | 30458 | 2292 | 2274 | random 2 | 7/7 |  |
| amp | 670 | Line 6 Kinetic | guitar | 2250 |  | 25309 | 1905 | 1905 | factory, no signal | 9/9 |  |
| amp | 674 | Line 6 Carillon | guitar | 2250 |  | 25295 | 1904 | 1904 | max, bools on | 9/9 |  |
| amp | 39 | US Deluxe Nrm | guitar | 2222 |  | 25697 | 1934 | 1934 | random 2 | 7/7 |  |
| amp | 789 | Mandarin Bass200 | bass | 2200 |  | 25745 | 1937 | 1937 | factory, no signal | 7/7 |  |
| amp | 815 | US Super Nrm | guitar | 2200 | 30676 | 24489 | 1843 | 1843 | factory, no signal | 9/9 |  |
| amp | 328 | Line 6 Fatality | guitar | 2185 |  | 26637 | 2005 | 2005 | random 3 | 7/7 |  |
| amp | 19 | Divided Duo | guitar | 2155 |  | 26525 | 1996 | 1996 | min, bools off | 7/7 |  |
| amp | 306 | Matchstick Ch1 | guitar | 2150 | 35436 | 26621 | 2003 | 2003 | factory, no signal | 7/7 |  |
| amp | 6 | Ampeg B-15NF | bass | 2122 |  | 25426 | 1913 | 1913 | random 3 | 7/7 |  |
| amp | 24 | Interstate Zed | guitar | 2113 |  | 24796 | 1866 | 1866 | factory, no signal | 7/7 |  |
| amp | 28 | Line 6 Epic | guitar | 2095 |  | 25250 | 1900 | 1900 | random 3 | 7/7 |  |
| amp | 307 | Matchstick Ch2 | guitar | 2075 |  | 25548 | 1923 | 1923 | factory, no signal | 7/7 |  |
| amp | 322 | Line 6 2204 Mod | guitar | 2075 |  | 27247 | 2050 | 2075 | random 1 | 7/7 |  |
| amp | 0 | Cali 400 Ch1 | bass | 2064 | 31710 | 25093 | 1888 | 1888 | factory, no signal | 7/7 |  |
| amp | 1 | Cali 400 Ch2 | bass | 2064 |  | 26303 | 1979 | 1979 | min, bools off | 7/7 |  |
| amp | 512 | Placater Clean | guitar | 2050 | 30772 | 23877 | 1797 | 1797 | factory, no signal | 7/7 |  |
| amp | 20 | Essex A15 | guitar | 2049 |  | 25521 | 1921 | 1921 | min, bools off | 7/7 |  |
| amp | 7 | A30 Fawn Brt | guitar | 1937 |  | 24092 | 1813 | 1813 | factory, no signal | 7/7 |  |
| amp | 8 | A30 Fawn Nrm | guitar | 1930 | 28957 | 24476 | 1842 | 1842 | random 1 | 7/7 |  |
| amp | 486 | Agua 51 | bass | 1900 | 27344 | 21237 | 1598 | 1598 | factory | 9/9 |  |
| amp | 655 | Line 6 Ventoux | guitar | 1800 |  | 19496 | 1467 | 1467 | factory | 7/7 |  |
| amp | 27 | Line 6 Elektrik | guitar | 1795 |  | 21836 | 1643 | 1643 | random 2 | 7/7 |  |
| amp | 339 | Line 6 Litigator | guitar | 1700 | 27489 | 20108 | 1513 | 1513 | min, bools off | 7/7 |  |
| amp | 672 | Line 6 Clarity | guitar | 1700 |  | 21230 | 1598 | 1598 | max, bools on | 9/9 |  |
| amp | 519 | Ampeg SVT-4 PRO | bass | 1650 | 23066 | 18140 | 1365 | 1365 | max, bools on | 9/9 |  |
| amp | 349 | Line 6 Badonk | guitar | 1625 |  | 19516 | 1469 | 1469 | min, bools off | 7/7 |  |
| amp | 3 | G Cougar 800 | bass | 1530 |  | 18951 | 1426 | 1426 | max, bools on | 9/9 |  |
| amp | 35 | Soup Pro | guitar | 1456 |  | 17849 | 1343 | 1343 | random 2 | 7/7 |  |
| amp | 365 | Busy One Jump | bass | 1400 |  | 14715 | 1108 | 1108 | max, bools on | 9/9 |  |
| amp | 25 | Jazz Rivet 120 | guitar | 1286 | 19752 | 15570 | 1172 | 1172 | factory, no signal | 7/7 |  |
| amp | 43 | US Small Tweed | guitar | 1209 |  | 17891 | 1347 | 1209 | random 1 | 7/7 | load above Line 6 cost |
| amp | 2 | Cali Bass | bass | 1147 |  | 13967 | 1051 | 1051 | random 2 | 7/7 |  |
| amp | 350 | Woody Blue | bass | 1100 | 15885 | 14178 | 1067 | 1067 | random 2 | 9/9 |  |
| amp | 760 | Agua Sledge | bass | 1000 | 13951 | 11487 | 865 | 865 | factory, no signal | 7/7 |  |
| amp | 363 | Busy One Ch1 | bass | 800 |  | 8525 | 642 | 642 | max, bools on | 9/9 |  |
| amp | 364 | Busy One Ch2 | bass | 800 |  | 7769 | 585 | 585 | min, bools on | 9/9 |  |
| amp | 343 | Del Sol 300 | bass | 775 | 12957 | 8665 | 652 | 652 | factory, no signal | 9/9 |  |
| preamp | 824 | EV Panama Red | guitar | 2900 |  | 32513 | 2447 | 2447 | factory, no signal | 7/7 |  |
| preamp | 702 | Line 6 Oblivion | guitar | 2700 |  | 30816 | 2319 | 2319 | factory, no signal | 9/9 |  |
| preamp | 746 | PV VitriolCrunch | guitar | 2650 |  | 33421 | 2515 | 2515 | random 1 | 7/7 |  |
| preamp | 747 | PV Vitriol Lead | guitar | 2650 |  | 31612 | 2379 | 2379 | factory, no signal | 7/7 |  |
| preamp | 704 | Line 6 Voltage | guitar | 2550 |  | 29203 | 2198 | 2198 | factory, no signal | 9/9 |  |
| preamp | 706 | Line6 Aristocrat | guitar | 2350 |  | 27185 | 2046 | 2046 | factory, no signal | 9/9 |  |
| preamp | 703 | Line 6 Kinetic | guitar | 2250 |  | 25951 | 1953 | 1953 | max, bools on | 9/9 |  |
| preamp | 707 | Line 6 Carillon | guitar | 2250 |  | 26311 | 1980 | 1980 | factory, no signal | 9/9 |  |
| preamp | 765 | PV Vitriol Clean | guitar | 2200 |  | 25660 | 1931 | 1931 | factory, no signal | 7/7 |  |
| preamp | 779 | Grammatico GSG | guitar | 2200 |  | 24724 | 1861 | 1861 | factory, no signal | 9/9 |  |
| preamp | 826 | EV Panama Blue | guitar | 2200 |  | 24537 | 1847 | 1847 | factory, no signal | 7/7 |  |
| preamp | 202 | Brit Plexi Jump | guitar | 2043 |  | 25033 | 1884 | 1884 | factory, no signal | 7/7 |  |
| preamp | 546 | Revv Gen Red | guitar | 2000 |  | 21753 | 1637 | 1637 | factory, no signal | 7/7 |  |
| preamp | 562 | Revv Gen Purple | guitar | 2000 |  | 21604 | 1626 | 1626 | factory, no signal | 7/7 |  |
| preamp | 822 | German Xtra Red | guitar | 2000 |  | 22999 | 1731 | 1731 | max, bools on | 9/9 |  |
| preamp | 788 | Brit 2203 | guitar | 1950 |  | 32362 | 2435 | 1950 | factory, no signal | 9/9 | load above Line 6 cost |
| preamp | 668 | Moo)))n Jump | guitar | 1900 |  | 21717 | 1634 | 1634 | factory, no signal | 7/7 |  |
| preamp | 487 | Agua 51 | bass | 1889 |  | 20858 | 1570 | 1570 | max, bools on | 9/9 |  |
| preamp | 191 | Ampeg SVT Nrm | bass | 1864 |  | 22223 | 1673 | 1673 | factory | 7/7 |  |
| preamp | 483 | Brit Trem Jump | guitar | 1860 |  | 23295 | 1753 | 1753 | random 3 | 7/7 |  |
| preamp | 190 | Ampeg SVT Brt | bass | 1855 |  | 22199 | 1671 | 1671 | random 2 | 7/7 |  |
| preamp | 501 | Placater Dirty | guitar | 1850 | 30988 | 23320 | 1755 | 1755 | factory, no signal | 9/9 |  |
| preamp | 537 | GrammaticoLG Jmp | guitar | 1850 |  | 24262 | 1826 | 1850 | factory, no signal | 7/7 |  |
| preamp | 600 | Das Benzin Lead | guitar | 1850 |  | 21343 | 1606 | 1606 | min, bools off | 7/7 |  |
| preamp | 196 | Brit 2204 | guitar | 1846 |  | 24959 | 1878 | 1846 | random 3 | 7/7 | load above Line 6 cost |
| preamp | 330 | Line 6 2204 Mod | guitar | 1830 |  | 22391 | 1685 | 1685 | factory, no signal | 7/7 |  |
| preamp | 503 | Cali Texas Ch 2 | guitar | 1800 |  | 20441 | 1538 | 1538 | factory, no signal | 7/7 |  |
| preamp | 662 | Line 6 Ventoux | guitar | 1800 |  | 19793 | 1490 | 1490 | factory, no signal | 7/7 |  |
| preamp | 763 | Line 6 Elmsley | guitar | 1800 |  | 20711 | 1559 | 1559 | factory, no signal | 7/7 |  |
| preamp | 329 | Line 6 Fatality | guitar | 1798 |  | 23182 | 1745 | 1745 | random 2 | 7/7 |  |
| preamp | 204 | Cali Rectifire | guitar | 1775 |  | 21514 | 1619 | 1619 | factory, no signal | 7/7 |  |
| preamp | 220 | Solo Lead OD | guitar | 1755 |  | 20902 | 1573 | 1573 | factory, no signal | 7/7 |  |
| preamp | 208 | German Mahadeva | guitar | 1751 |  | 21079 | 1586 | 1586 | factory, no signal | 7/7 |  |
| preamp | 214 | Line 6 Epic | guitar | 1726 |  | 20630 | 1553 | 1553 | factory, no signal | 7/7 |  |
| preamp | 195 | ANGL Meteor | guitar | 1714 |  | 22471 | 1691 | 1714 | max, bools off | 9/9 |  |
| preamp | 201 | Brit Plexi Brt | guitar | 1712 |  | 21481 | 1617 | 1617 | factory, no signal | 7/7 |  |
| preamp | 664 | Moo)))n Nrm | guitar | 1700 |  | 18727 | 1409 | 1409 | factory, no signal | 7/7 |  |
| preamp | 705 | Line 6 Clarity | guitar | 1700 |  | 18690 | 1407 | 1407 | factory, no signal | 9/9 |  |
| preamp | 820 | German Xtra Blue | guitar | 1700 |  | 18881 | 1421 | 1421 | factory, no signal | 9/9 |  |
| preamp | 342 | Line 6 Litigator | guitar | 1685 |  | 21889 | 1647 | 1647 | min, bools off | 7/7 |  |
| preamp | 215 | Mail Order Twin | guitar | 1670 |  | 19640 | 1478 | 1478 | min, bools off | 7/7 |  |
| preamp | 485 | Cartographer | guitar | 1660 |  | 19842 | 1493 | 1493 | min, bools on | 9/9 |  |
| preamp | 354 | Line 6 Badonk | guitar | 1650 |  | 17826 | 1342 | 1342 | factory, no signal | 7/7 |  |
| preamp | 785 | US Dripman Nrm | guitar | 1650 |  | 18257 | 1374 | 1374 | min, bools on | 9/9 |  |
| preamp | 398 | Voltage Queen | guitar | 1639 |  | 21204 | 1596 | 1596 | min, bools off | 7/7 |  |
| preamp | 520 | Ampeg SVT-4 PRO | bass | 1635 |  | 15470 | 1164 | 1164 | max, bools on | 9/9 |  |
| preamp | 311 | Matchstick Jump | guitar | 1625 |  | 21366 | 1608 | 1625 | factory, no signal | 7/7 |  |
| preamp | 543 | Fullerton Jump | guitar | 1600 |  | 22586 | 1700 | 1600 | max, bools off | 7/7 | load above Line 6 cost |
| preamp | 602 | Das Benzin Mega | guitar | 1600 |  | 17890 | 1346 | 1346 | factory | 7/7 |  |
| preamp | 666 | Moo)))n Brt | guitar | 1600 |  | 17325 | 1304 | 1304 | random 1 | 7/7 |  |
| preamp | 315 | Cali IV Lead | guitar | 1575 |  | 20923 | 1575 | 1575 | random 2 | 7/7 |  |
| preamp | 338 | Archetype Lead | guitar | 1575 |  | 20290 | 1527 | 1527 | min, bools off | 7/7 |  |
| preamp | 481 | Brit Trem Nrm | guitar | 1565 |  | 19543 | 1471 | 1471 | factory | 7/7 |  |
| preamp | 482 | Brit Trem Brt | guitar | 1565 |  | 19060 | 1435 | 1435 | random 2 | 7/7 |  |
| preamp | 217 | PV Panama | guitar | 1529 |  | 19890 | 1497 | 1497 | factory, no signal | 7/7 |  |
| preamp | 515 | Cali Texas Ch 1 | guitar | 1500 |  | 17303 | 1302 | 1302 | factory, no signal | 7/7 |  |
| preamp | 592 | US Princess | guitar | 1500 |  | 16631 | 1252 | 1252 | max, bools off | 7/7 |  |
| preamp | 818 | US Super Vib | guitar | 1500 |  | 17411 | 1310 | 1310 | random 3 | 9/9 |  |
| preamp | 230 | WhoWatt 100 | guitar | 1497 |  | 17886 | 1346 | 1346 | factory, no signal | 7/7 |  |
| preamp | 226 | US Deluxe Vib | guitar | 1466 |  | 18663 | 1405 | 1405 | factory, no signal | 7/7 |  |
| preamp | 212 | Line 6 Doom | guitar | 1455 |  | 19187 | 1444 | 1455 | random 3 | 7/7 |  |
| preamp | 209 | German Ubersonic | guitar | 1451 |  | 19701 | 1483 | 1451 | min, bools off | 7/7 | load above Line 6 cost |
| preamp | 222 | Stone Age 185 | guitar | 1443 |  | 17315 | 1303 | 1303 | random 1 | 7/7 |  |
| preamp | 218 | Solo Lead Clean | guitar | 1440 |  | 17332 | 1304 | 1304 | min, bools off | 7/7 |  |
| preamp | 219 | Solo Lead Crunch | guitar | 1440 |  | 17325 | 1304 | 1304 | factory | 7/7 |  |
| preamp | 316 | Cali IV Rhythm 1 | guitar | 1425 |  | 17603 | 1325 | 1325 | factory, no signal | 7/7 |  |
| preamp | 317 | Cali IV Rhythm 2 | guitar | 1425 |  | 20473 | 1541 | 1425 | min, bools off | 7/7 | load above Line 6 cost |
| preamp | 213 | Line 6 Elektrik | guitar | 1412 |  | 16929 | 1274 | 1274 | factory, no signal | 7/7 |  |
| preamp | 385 | Derailed Ingrid | guitar | 1410 |  | 16956 | 1276 | 1276 | factory, no signal | 7/7 |  |
| preamp | 228 | US Double Vib | guitar | 1407 |  | 16664 | 1254 | 1254 | factory, no signal | 7/7 |  |
| preamp | 536 | GrammaticoLG Brt | guitar | 1400 |  | 18325 | 1379 | 1400 | random 3 | 7/7 |  |
| preamp | 538 | GrammaticoLG Nrm | guitar | 1400 |  | 19546 | 1471 | 1400 | factory, no signal | 7/7 | load above Line 6 cost |
| preamp | 372 | Busy One Jump | bass | 1375 |  | 14312 | 1077 | 1077 | max, bools on | 9/9 |  |
| preamp | 221 | Soup Pro | guitar | 1371 |  | 16882 | 1271 | 1271 | factory, no signal | 7/7 |  |
| preamp | 790 | Mandarin Bass200 | bass | 1350 |  | 14195 | 1068 | 1068 | factory, no signal | 7/7 |  |
| preamp | 198 | Brit J45 Nrm | guitar | 1348 |  | 16892 | 1271 | 1271 | factory, no signal | 7/7 |  |
| preamp | 197 | Brit J45 Brt | guitar | 1345 |  | 17745 | 1336 | 1345 | random 3 | 7/7 |  |
| preamp | 216 | Mandarin 80 | guitar | 1342 |  | 16457 | 1239 | 1239 | random 1 | 7/7 |  |
| preamp | 619 | Mandarin Rocker | guitar | 1342 |  | 21858 | 1645 | 1342 | random 2 | 7/7 | load above Line 6 cost |
| preamp | 337 | Archetype Clean | guitar | 1325 |  | 17409 | 1310 | 1325 | max, bools on | 9/9 |  |
| preamp | 199 | Brit P75 Brt | guitar | 1318 |  | 15731 | 1184 | 1184 | factory, no signal | 7/7 |  |
| preamp | 200 | Brit P75 Nrm | guitar | 1318 |  | 16492 | 1241 | 1241 | random 2 | 7/7 |  |
| preamp | 203 | Brit Plexi Nrm | guitar | 1318 |  | 20437 | 1538 | 1318 | factory | 7/7 | load above Line 6 cost |
| preamp | 816 | US Super Nrm | guitar | 1300 |  | 13598 | 1024 | 1024 | factory, no signal | 9/9 |  |
| preamp | 186 | Cali 400 Ch1 | bass | 1257 |  | 15051 | 1133 | 1133 | factory, no signal | 7/7 |  |
| preamp | 187 | Cali 400 Ch2 | bass | 1257 |  | 15044 | 1132 | 1132 | factory, no signal | 7/7 |  |
| preamp | 205 | Divided Duo | guitar | 1212 |  | 14997 | 1129 | 1129 | min, bools off | 7/7 |  |
| preamp | 223 | Tweed Blues Brt | guitar | 1206 |  | 13724 | 1033 | 1033 | max, bools off | 7/7 |  |
| preamp | 224 | Tweed Blues Nrm | guitar | 1206 |  | 13695 | 1031 | 1031 | random 3 | 7/7 |  |
| preamp | 207 | Essex A30 | guitar | 1204 |  | 15901 | 1197 | 1204 | max, bools off | 7/7 |  |
| preamp | 227 | US Double Nrm | guitar | 1201 |  | 13874 | 1044 | 1044 | factory | 7/7 |  |
| preamp | 542 | Fullerton Brt | guitar | 1200 |  | 13512 | 1017 | 1017 | factory, no signal | 7/7 |  |
| preamp | 544 | Fullerton Nrm | guitar | 1200 |  | 16165 | 1217 | 1200 | factory | 7/7 |  |
| preamp | 229 | US Small Tweed | guitar | 1187 |  | 14134 | 1064 | 1064 | factory, no signal | 7/7 |  |
| preamp | 188 | Cali Bass | bass | 1173 |  | 14467 | 1089 | 1089 | random 3 | 7/7 |  |
| preamp | 192 | Ampeg B-15NF | bass | 1131 |  | 13134 | 989 | 989 | factory, no signal | 7/7 |  |
| preamp | 206 | Essex A15 | guitar | 1110 |  | 13191 | 993 | 993 | factory, no signal | 7/7 |  |
| preamp | 189 | G Cougar 800 | bass | 1100 |  | 14802 | 1114 | 1100 | random 2 | 9/9 |  |
| preamp | 309 | Matchstick Ch1 | guitar | 1090 |  | 14790 | 1113 | 1090 | factory | 7/7 |  |
| preamp | 210 | Interstate Zed | guitar | 1054 |  | 11718 | 882 | 882 | random 2 | 7/7 |  |
| preamp | 513 | Placater Clean | guitar | 1050 |  | 14201 | 1069 | 1050 | max, bools off | 7/7 |  |
| preamp | 310 | Matchstick Ch2 | guitar | 1025 |  | 13790 | 1038 | 1025 | random 1 | 7/7 |  |
| preamp | 225 | US Deluxe Nrm | guitar | 1016 |  | 16128 | 1214 | 1016 | random 1 | 7/7 | load above Line 6 cost |
| preamp | 193 | A30 Fawn Brt | guitar | 1007 |  | 13153 | 990 | 1007 | factory, no signal | 7/7 |  |
| preamp | 761 | Agua Sledge | bass | 1000 |  | 12089 | 910 | 910 | factory, no signal | 7/7 |  |
| preamp | 194 | A30 Fawn Nrm | guitar | 992 |  | 12535 | 944 | 944 | factory, no signal | 7/7 |  |
| preamp | 231 | Studio Tube Pre | mic | 843 | 11111 | 9618 | 724 | 724 | random 3 | 9/9 |  |
| preamp | 353 | Woody Blue | bass | 825 |  | 9293 | 700 | 700 | factory, no signal | 9/9 |  |
| preamp | 211 | Jazz Rivet 120 | guitar | 773 |  | 11424 | 860 | 773 | max, bools off | 7/7 | load above Line 6 cost |
| preamp | 370 | Busy One Ch1 | bass | 725 |  | 7358 | 554 | 554 | factory, no signal | 9/9 |  |
| preamp | 371 | Busy One Ch2 | bass | 700 |  | 6717 | 506 | 506 | factory, no signal | 9/9 |  |
| preamp | 344 | Del Sol 300 | bass | 360 |  | 4751 | 358 | 360 | factory, no signal | 9/9 |  |
| distortion | 565 | Legendary Drive | stereo | 3100 |  | 32404 | 2438 | 2438 | factory, no signal | 7/7 |  |
| distortion | 676 | Vital Dist | stereo | 3000 |  | 35363 | 2661 | 2661 | factory, no signal | 7/7 |  |
| distortion | 550 | Tone Sovereign | stereo | 2850 |  | 25304 | 1904 | 1904 | min, bools off | 9/9 |  |
| distortion | 783 | Prize Drive | stereo | 2850 |  | 32477 | 2444 | 2444 | factory, no signal | 9/9 |  |
| distortion | 374 | Clawthorn Drive | stereo | 2575 |  | 24717 | 1860 | 1860 | min, bools on | 9/9 |  |
| distortion | 522 | Ampeg Scrambler | stereo | 2375 |  | 30052 | 2262 | 2262 | factory, no signal | 7/7 |  |
| distortion | 583 | Horizon Drive | stereo | 2200 |  | 25424 | 1913 | 1913 | factory, no signal | 9/9 |  |
| distortion | 594 | Ballistic Fuzz | stereo | 2200 |  | 26854 | 2021 | 2021 | factory, no signal | 7/7 |  |
| distortion | 749 | Dark Dove Fuzz | stereo | 1900 |  | 21808 | 1641 | 1641 | random 2 | 7/7 |  |
| distortion | 556 | Xenomorph Fuzz | stereo | 1850 |  | 17753 | 1336 | 1336 | factory, no signal | 7/7 |  |
| distortion | 321 | Wringer Fuzz | stereo | 1843 |  | 19791 | 1490 | 1490 | factory, no signal | 7/7 |  |
| distortion | 117 | Valve Driver | stereo | 1828 |  | 21956 | 1652 | 1652 | factory, no signal | 7/7 |  |
| distortion | 110 | Industrial Fuzz | stereo | 1760 |  | 24566 | 1849 | 1760 | factory, no signal | 9/9 | load above Line 6 cost |
| distortion | 387 | Thrifter Fuzz | stereo | 1705 |  | 22319 | 1680 | 1705 | random 1 | 7/7 |  |
| distortion | 507 | Deez One Mod | stereo | 1639 |  | 14517 | 1093 | 1093 | random 3 | 9/9 |  |
| distortion | 509 | Deez One Vintage | stereo | 1639 |  | 18398 | 1385 | 1385 | max, bools off | 7/7 |  |
| distortion | 112 | Minotaur | stereo | 1625 |  | 18723 | 1409 | 1409 | min, bools off | 7/7 |  |
| distortion | 564 | Legendary Drive | mono | 1600 |  | 19246 | 1448 | 1448 | min, bools off | 7/7 |  |
| distortion | 622 | Ratatouille Dist | stereo | 1600 |  | 18264 | 1375 | 1375 | max, bools off | 7/7 |  |
| distortion | 675 | Vital Dist | mono | 1550 | 22707 | 19010 | 1431 | 1431 | max, bools off | 7/7 |  |
| distortion | 289 | KWB | stereo | 1505 |  | 13292 | 1001 | 1001 | random 3 | 7/7 |  |
| distortion | 548 | Heir Apparent | stereo | 1500 |  | 15440 | 1162 | 1162 | max, bools on | 9/9 |  |
| distortion | 549 | Tone Sovereign | mono | 1500 |  | 12478 | 939 | 939 | min, bools on | 9/9 |  |
| distortion | 567 | Bighorn Fuzz | stereo | 1500 |  | 16120 | 1213 | 1213 | random 2 | 7/7 |  |
| distortion | 680 | Pillars | stereo | 1500 |  | 18692 | 1407 | 1407 | random 1 | 7/7 |  |
| distortion | 782 | Prize Drive | mono | 1500 | 19861 | 16139 | 1215 | 1215 | factory, no signal | 9/9 |  |
| distortion | 352 | Obsidian 7000 | stereo | 1485 |  | 18311 | 1378 | 1378 | min, bools on | 9/9 |  |
| distortion | 554 | Alpaca Rouge | stereo | 1450 |  | 12250 | 922 | 922 | factory | 7/7 |  |
| distortion | 115 | Triangle Fuzz | stereo | 1409 |  | 11710 | 882 | 882 | max, bools off | 7/7 |  |
| distortion | 800 | Regal Bass DI | stereo | 1350 |  | 14368 | 1081 | 1081 | min, bools on | 9/9 |  |
| distortion | 369 | Clawthorn Drive | mono | 1340 | 15198 | 12518 | 942 | 942 | min, bools on | 9/9 |  |
| distortion | 521 | Ampeg Scrambler | mono | 1250 | 18770 | 15208 | 1145 | 1145 | factory | 7/7 |  |
| distortion | 524 | ZeroAmp Bass DI | stereo | 1250 |  | 14571 | 1097 | 1097 | max, bools off | 7/7 |  |
| distortion | 582 | Horizon Drive | mono | 1200 | 15318 | 12539 | 944 | 944 | random 3 | 9/9 |  |
| distortion | 593 | Ballistic Fuzz | mono | 1200 |  | 13736 | 1034 | 1034 | min, bools off | 7/7 |  |
| distortion | 320 | Wringer Fuzz | mono | 1182 |  | 10121 | 762 | 762 | random 1 | 7/7 |  |
| distortion | 526 | Dhyana Drive | stereo | 1175 |  | 10970 | 826 | 826 | max, bools off | 7/7 |  |
| distortion | 341 | Stupor OD | stereo | 1085 |  | 10750 | 809 | 809 | random 2 | 7/7 |  |
| distortion | 303 | Teemah! | stereo | 1025 |  | 11472 | 864 | 864 | factory, no signal | 7/7 |  |
| distortion | 113 | Scream 808 | stereo | 1008 |  | 10710 | 806 | 806 | random 3 | 7/7 |  |
| distortion | 555 | Xenomorph Fuzz | mono | 1000 |  | 9373 | 706 | 706 | factory, no signal | 7/7 |  |
| distortion | 585 | Swedish Chainsaw | stereo | 1000 |  | 10092 | 760 | 760 | factory, no signal | 7/7 |  |
| distortion | 748 | Dark Dove Fuzz | mono | 1000 |  | 11151 | 839 | 839 | factory, no signal | 7/7 |  |
| distortion | 98 | Industrial Fuzz | mono | 959 | 16065 | 13640 | 1027 | 959 | min, bools on | 9/9 | load above Line 6 cost |
| distortion | 105 | Valve Driver | mono | 952 | 13814 | 11386 | 857 | 857 | random 1 | 7/7 |  |
| distortion | 678 | Vital Boost | stereo | 950 |  | 10239 | 771 | 771 | factory, no signal | 4/4 |  |
| distortion | 116 | Tycoctavia Fuzz | stereo | 943 |  | 10267 | 773 | 773 | factory, no signal | 6/6 |  |
| distortion | 511 | Deranged Master | stereo | 925 | 10069 | 8387 | 632 | 632 | random 2 | 7/7 |  |
| distortion | 291 | Bitcrusher | stereo | 915 | 9909 | 8442 | 636 | 636 | random 1 | 7/7 |  |
| distortion | 389 | Kinky Boost | stereo | 910 | 14083 | 11944 | 899 | 910 | min, bools off | 9/9 |  |
| distortion | 386 | Thrifter Fuzz | mono | 900 | 14593 | 12194 | 918 | 900 | random 3 | 7/7 |  |
| distortion | 596 | Pocket Fuzz | stereo | 900 |  | 9386 | 707 | 707 | random 2 | 6/6 |  |
| distortion | 107 | Arbitrator Fuzz | stereo | 878 |  | 8092 | 609 | 609 | min, bools off | 6/6 |  |
| distortion | 506 | Deez One Mod | mono | 869 | 8743 | 8162 | 615 | 615 | factory, no signal | 9/9 |  |
| distortion | 508 | Deez One Vintage | mono | 869 | 11753 | 9753 | 734 | 734 | factory, no signal | 7/7 |  |
| distortion | 100 | Minotaur | mono | 855 | 10608 | 9991 | 752 | 752 | factory, no signal | 7/7 |  |
| distortion | 621 | Ratatouille Dist | mono | 850 |  | 9720 | 732 | 732 | random 2 | 7/7 |  |
| distortion | 114 | Top Secret OD | stereo | 827 |  | 7507 | 565 | 565 | random 1 | 6/6 |  |
| distortion | 118 | Vermin Dist | stereo | 809 |  | 7410 | 558 | 558 | random 2 | 7/7 |  |
| distortion | 108 | Compulsive Drive | stereo | 808 |  | 8989 | 677 | 677 | max, bools off | 9/9 |  |
| distortion | 288 | KWB | mono | 805 | 8128 | 7306 | 550 | 550 | factory, no signal | 7/7 |  |
| distortion | 428 | Octave Fuzz | legacy mono | 800 |  | 8787 | 662 | 662 | min, bools off | 7/7 |  |
| distortion | 553 | Alpaca Rouge | mono | 800 |  | 6601 | 497 | 497 | factory, no signal | 7/7 |  |
| distortion | 566 | Bighorn Fuzz | mono | 800 | 10226 | 8171 | 615 | 615 | factory, no signal | 7/7 |  |
| distortion | 679 | Pillars | mono | 800 | 11832 | 10829 | 815 | 800 | random 1 | 7/7 |  |
| distortion | 351 | Obsidian 7000 | mono | 788 | 11449 | 9314 | 701 | 701 | factory, no signal | 9/9 |  |
| distortion | 109 | Hedgehog D9 | stereo | 782 |  | 8888 | 669 | 669 | factory, no signal | 7/7 |  |
| distortion | 431 | Screamer | legacy mono | 760 | 9485 | 7819 | 589 | 589 | factory, no signal | 7/7 |  |
| distortion | 103 | Triangle Fuzz | mono | 750 |  | 6405 | 482 | 482 | factory, no signal | 7/7 |  |
| distortion | 547 | Heir Apparent | mono | 750 | 9571 | 9580 | 721 | 721 | random 3 | 9/9 |  |
| distortion | 799 | Regal Bass DI | mono | 750 | 10325 | 8180 | 616 | 616 | factory, no signal | 9/9 |  |
| distortion | 424 | Jet Fuzz | legacy mono | 700 |  | 9446 | 711 | 700 | random 3 | 7/7 |  |
| distortion | 523 | ZeroAmp Bass DI | mono | 700 |  | 6957 | 524 | 524 | factory, no signal | 7/7 |  |
| distortion | 432 | Sub Oct Fuzz | legacy mono | 650 | 7216 | 6259 | 471 | 471 | random 2 | 7/7 |  |
| distortion | 525 | Dhyana Drive | mono | 650 | 6297 | 5553 | 418 | 418 | random 2 | 7/7 |  |
| distortion | 418 | Buzz Saw | legacy mono | 600 | 7940 | 7747 | 583 | 600 | random 2 | 7/7 |  |
| distortion | 419 | Classic Dist | legacy mono | 600 |  | 5639 | 425 | 425 | factory, no signal | 7/7 |  |
| distortion | 420 | Colordrive | legacy mono | 600 |  | 5658 | 426 | 426 | factory, no signal | 7/7 |  |
| distortion | 421 | Facial Fuzz | legacy mono | 600 | 6641 | 5472 | 412 | 412 | min, bools off | 7/7 |  |
| distortion | 422 | Fuzz Pi | legacy mono | 600 |  | 5626 | 424 | 424 | factory, no signal | 7/7 |  |
| distortion | 423 | Heavy Dist | legacy mono | 600 |  | 7578 | 571 | 571 | min, bools off | 7/7 |  |
| distortion | 425 | Jumbo Fuzz | legacy mono | 600 |  | 5627 | 424 | 424 | random 3 | 7/7 |  |
| distortion | 426 | L6 Distortion | legacy mono | 600 |  | 5675 | 427 | 427 | min, bools off | 7/7 |  |
| distortion | 427 | L6 Drive | legacy mono | 600 |  | 5828 | 439 | 439 | min, bools off | 7/7 |  |
| distortion | 429 | Overdrive | legacy mono | 600 |  | 5646 | 425 | 425 | min, bools off | 7/7 |  |
| distortion | 434 | Tube Drive | legacy mono | 600 | 6405 | 5458 | 411 | 411 | max, bools off | 7/7 |  |
| distortion | 340 | Stupor OD | mono | 578 | 6641 | 6029 | 454 | 454 | factory, no signal | 7/7 |  |
| distortion | 302 | Teemah! | mono | 555 | 5940 | 5657 | 426 | 426 | random 2 | 7/7 |  |
| distortion | 101 | Scream 808 | mono | 550 | 6362 | 5714 | 430 | 430 | factory, no signal | 7/7 |  |
| distortion | 584 | Swedish Chainsaw | mono | 550 |  | 5120 | 386 | 386 | factory, no signal | 7/7 |  |
| distortion | 677 | Vital Boost | mono | 550 |  | 5357 | 404 | 404 | max, bools off | 4/4 |  |
| distortion | 510 | Deranged Master | mono | 520 | 5576 | 4821 | 363 | 363 | factory, no signal | 7/7 |  |
| distortion | 111 | Megaphone | stereo | 515 |  | 6163 | 464 | 464 | random 1 | 7/7 |  |
| distortion | 104 | Tycoctavia Fuzz | mono | 511 |  | 4507 | 340 | 340 | factory, no signal | 6/6 |  |
| distortion | 388 | Kinky Boost | mono | 509 | 10531 | 9850 | 742 | 509 | min, bools off | 9/9 | load above Line 6 cost |
| distortion | 290 | Bitcrusher | mono | 505 | 5079 | 4087 | 308 | 308 | random 1 | 7/7 |  |
| distortion | 595 | Pocket Fuzz | mono | 500 |  | 4522 | 341 | 341 | factory, no signal | 6/6 |  |
| distortion | 95 | Arbitrator Fuzz | mono | 476 | 5042 | 3760 | 283 | 283 | factory | 6/6 |  |
| distortion | 102 | Top Secret OD | mono | 459 | 4672 | 3655 | 275 | 275 | random 2 | 6/6 |  |
| distortion | 106 | Vermin Dist | mono | 449 | 4553 | 3540 | 267 | 267 | random 2 | 7/7 |  |
| distortion | 96 | Compulsive Drive | mono | 446 | 6779 | 5137 | 387 | 387 | factory | 9/9 |  |
| distortion | 97 | Hedgehog D9 | mono | 433 |  | 4633 | 349 | 349 | factory, no signal | 7/7 |  |
| distortion | 625 | Bronze Master | legacy mono | 350 |  | 3273 | 247 | 350 | factory, no signal | 2/2 | factory knobs only |
| distortion | 626 | Killer Z | legacy mono | 350 |  | 3025 | 228 | 350 | factory, no signal | 2/2 | factory knobs only |
| distortion | 99 | Megaphone | mono | 341 |  | 2527 | 191 | 191 | factory, no signal | 7/7 |  |
| dynamics | 786 | Feedbacker | mono | 2200 | 30247 | 26849 | 2021 | 2200 | factory | 2/2 | factory knobs only |
| dynamics | 126 | Red Squeeze | stereo | 1223 |  | 16908 | 1273 | 1223 | max, bools off | 7/7 | load above Line 6 cost |
| dynamics | 125 | LA Studio Comp | stereo | 1080 | 15632 | 12430 | 936 | 936 | factory, no signal | 9/9 |  |
| dynamics | 477 | Kinky Comp | stereo | 1010 |  | 16376 | 1233 | 1010 | min, bools off | 7/7 | load above Line 6 cost |
| dynamics | 652 | Ampeg Opto Comp | stereo | 950 |  | 12006 | 904 | 904 | factory, no signal | 7/7 |  |
| dynamics | 558 | Rochester Comp | stereo | 900 |  | 5867 | 442 | 442 | factory, no signal | 7/7 |  |
| dynamics | 121 | Red Squeeze | mono | 897 | 9627 | 9472 | 713 | 713 | random 1 | 7/7 |  |
| dynamics | 368 | 3-Band Comp | stereo | 800 |  | 10240 | 771 | 771 | factory, no signal | 9/9 |  |
| dynamics | 417 | Boost Comp | legacy mono | 600 |  | 5442 | 410 | 410 | factory, no signal | 7/7 |  |
| dynamics | 651 | Ampeg Opto Comp | mono | 600 | 6950 | 6225 | 469 | 469 | factory, no signal | 7/7 |  |
| dynamics | 120 | LA Studio Comp | mono | 578 | 10409 | 6785 | 511 | 511 | max, bools off | 9/9 |  |
| dynamics | 476 | Kinky Comp | mono | 535 | 7648 | 7124 | 536 | 535 | random 2 | 7/7 |  |
| dynamics | 598 | Horizon Gate | stereo | 500 |  | 5309 | 400 | 400 | min, bools off | 9/9 |  |
| dynamics | 557 | Rochester Comp | mono | 450 | 3779 | 3190 | 241 | 241 | random 1 | 7/7 |  |
| dynamics | 367 | 3-Band Comp | mono | 400 |  | 5158 | 389 | 400 | factory | 7/7 |  |
| dynamics | 415 | Blue Comp | legacy mono | 340 |  | 4124 | 311 | 311 | random 2 | 6/6 |  |
| dynamics | 416 | Blue Comp Treb | legacy mono | 340 |  | 4079 | 307 | 307 | random 1 | 6/6 |  |
| dynamics | 430 | Red Comp | legacy mono | 340 |  | 4096 | 309 | 309 | max, bools off | 6/6 |  |
| dynamics | 433 | Tube Comp | legacy mono | 330 | 3902 | 5329 | 401 | 330 | min, bools off | 6/6 | load above Line 6 cost |
| dynamics | 435 | Vetta Comp | legacy mono | 330 |  | 5939 | 447 | 330 | min, bools off | 6/6 | load above Line 6 cost |
| dynamics | 436 | Vetta Juice | legacy mono | 330 |  | 4060 | 306 | 330 | random 1 | 6/6 |  |
| dynamics | 597 | Horizon Gate | mono | 300 | 2175 | 2639 | 199 | 199 | factory | 9/9 |  |
| dynamics | 124 | Deluxe Comp | stereo | 297 | 6489 | 3877 | 292 | 297 | random 1 | 7/7 |  |
| dynamics | 127 | Hard Gate | stereo | 218 |  | 1912 | 144 | 144 | factory, no signal | 7/7 |  |
| dynamics | 362 | Autoswell | stereo | 215 |  | 1601 | 121 | 121 | min, bools on | 9/9 |  |
| dynamics | 128 | Noise Gate | stereo | 190 |  | 873 | 66 | 66 | random 3 | 7/7 |  |
| dynamics | 361 | Autoswell | mono | 180 | 1592 | 2273 | 172 | 180 | factory | 9/9 |  |
| dynamics | 119 | Deluxe Comp | mono | 175 | 1820 | 2308 | 174 | 175 | random 1 | 7/7 |  |
| dynamics | 123 | Noise Gate | mono | 150 | 867 | 2628 | 198 | 150 | min, bools off | 7/7 | load above Line 6 cost |
| dynamics | 122 | Hard Gate | mono | 115 | 1007 | 1624 | 123 | 115 | factory, no signal | 7/7 |  |
| eq | 581 | Acoustic Sim | stereo | 1250 |  | 13476 | 1014 | 1014 | factory, no signal | 7/7 |  |
| eq | 580 | Acoustic Sim | mono | 700 |  | 8530 | 642 | 642 | random 3 | 7/7 |  |
| eq | 324 | Cali Q Graphic | stereo | 299 |  | 2793 | 211 | 211 | random 1 | 7/7 |  |
| eq | 134 | Low and High Cut | stereo | 271 | 2795 | 1917 | 145 | 145 | factory | 7/7 |  |
| eq | 133 | 10 Band Graphic | stereo | 266 |  | 2848 | 215 | 215 | factory, no signal | 7/7 |  |
| eq | 135 | Parametric | stereo | 252 | 2912 | 2579 | 195 | 195 | factory | 7/7 |  |
| eq | 131 | Parametric | mono | 244 | 1490 | 2039 | 154 | 154 | factory, no signal | 7/7 |  |
| eq | 528 | Low/High Shelf | stereo | 225 |  | 979 | 74 | 74 | random 3 | 7/7 |  |
| eq | 530 | Tilt | stereo | 225 |  | 927 | 70 | 70 | random 2 | 7/7 |  |
| eq | 130 | Low and High Cut | mono | 217 | 1139 | 2311 | 174 | 174 | random 3 | 7/7 |  |
| eq | 323 | Cali Q Graphic | mono | 213 |  | 3172 | 239 | 213 | max, bools off | 7/7 | load above Line 6 cost |
| eq | 527 | Low/High Shelf | mono | 200 | 851 | 966 | 73 | 73 | min, bools off | 7/7 |  |
| eq | 529 | Tilt | mono | 200 |  | 1239 | 94 | 94 | min, bools off | 7/7 |  |
| eq | 129 | 10 Band Graphic | mono | 182 | 3917 | 2175 | 164 | 182 | random 3 | 7/7 |  |
| eq | 136 | Simple EQ | stereo | 163 |  | 1760 | 133 | 133 | random 1 | 7/7 |  |
| eq | 132 | Simple EQ | mono | 128 | 1580 | 1175 | 89 | 89 | min, bools off | 7/7 |  |
| modulation | 576 | Poly Detune | mono | 3600 |  | 46207 | 3477 | 3477 | random 2 | 7/7 |  |
| modulation | 453 | 80A Flanger | legacy stereo | 1700 |  | 13039 | 982 | 982 | random 3 | 9/9 |  |
| modulation | 654 | Ampeg Liquifier | stereo | 1700 | 27573 | 21413 | 1612 | 1612 | factory, no signal | 9/9 |  |
| modulation | 393 | Double Take | stereo | 1410 | 24156 | 21658 | 1630 | 1410 | random 1 | 7/7 | load above Line 6 cost |
| modulation | 169 | Gray Flanger | stereo | 1373 | 18466 | 16480 | 1240 | 1240 | random 2 | 9/9 |  |
| modulation | 773 | Triple Rotary | stereo | 1300 |  | 15657 | 1179 | 1179 | random 3 | 9/9 |  |
| modulation | 392 | Double Take | mono | 1280 |  | 18578 | 1398 | 1280 | max, bools off | 7/7 | load above Line 6 cost |
| modulation | 168 | Courtesan Flange | stereo | 1269 |  | 19466 | 1465 | 1269 | random 1 | 9/9 | load above Line 6 cost |
| modulation | 170 | Harmonic Flanger | stereo | 1256 | 17167 | 15585 | 1173 | 1173 | random 1 | 9/9 |  |
| modulation | 470 | Rotary Drum | legacy stereo | 1125 |  | 16296 | 1227 | 1125 | min, bools on | 9/9 | load above Line 6 cost |
| modulation | 471 | Rotary Drum/Horn | legacy stereo | 1125 |  | 14090 | 1061 | 1061 | random 2 | 9/9 |  |
| modulation | 376 | PlastiChorus | stereo | 1025 | 14375 | 12575 | 947 | 947 | max, bools off | 9/9 |  |
| modulation | 176 | 145 Rotary | stereo | 1009 |  | 13075 | 984 | 1009 | random 3 | 9/9 |  |
| modulation | 177 | Vibe Rotary | stereo | 1007 |  | 12957 | 975 | 975 | max, bools on | 9/9 |  |
| modulation | 175 | 122 Rotary | stereo | 1001 |  | 13077 | 984 | 1001 | min, bools off | 9/9 |  |
| modulation | 604 | Retro Reel | stereo | 1000 | 13793 | 11171 | 841 | 841 | factory | 7/7 |  |
| modulation | 180 | Bubble Vibrato | stereo | 949 | 12550 | 12859 | 968 | 949 | min, bools on | 9/9 |  |
| modulation | 165 | 70s Chorus | stereo | 942 | 12394 | 10488 | 790 | 790 | factory, no signal | 9/9 |  |
| modulation | 653 | Ampeg Liquifier | mono | 900 | 13143 | 11085 | 835 | 835 | factory, no signal | 9/9 |  |
| modulation | 454 | AC Flanger | legacy stereo | 800 |  | 11900 | 896 | 800 | max, bools off | 9/9 | load above Line 6 cost |
| modulation | 167 | Trinity Chorus | stereo | 759 | 12718 | 9649 | 726 | 726 | factory, no signal | 9/9 |  |
| modulation | 157 | Gray Flanger | mono | 745 | 9454 | 8499 | 640 | 640 | factory | 9/9 |  |
| modulation | 156 | Courtesan Flange | mono | 701 |  | 8657 | 652 | 652 | min, bools on | 9/9 |  |
| modulation | 457 | Barberpole | legacy stereo | 700 |  | 7627 | 574 | 574 | max, bools off | 9/9 |  |
| modulation | 461 | Frequency Shift | legacy stereo | 700 |  | 7644 | 576 | 576 | random 1 | 7/7 |  |
| modulation | 560 | Pebble Phaser | stereo | 700 |  | 11183 | 842 | 700 | random 3 | 9/9 | load above Line 6 cost |
| modulation | 158 | Harmonic Flanger | mono | 689 | 8541 | 7985 | 601 | 601 | random 1 | 9/9 |  |
| modulation | 174 | Pitch Ring Mod | stereo | 570 |  | 8447 | 636 | 570 | random 1 | 7/7 | load above Line 6 cost |
| modulation | 375 | PlastiChorus | mono | 550 |  | 6100 | 459 | 459 | random 1 | 9/9 |  |
| modulation | 166 | Chorus | stereo | 548 | 6810 | 6755 | 509 | 509 | min, bools off | 9/9 |  |
| modulation | 305 | Dynamix Flanger | stereo | 530 |  | 6272 | 472 | 472 | random 1 | 9/9 |  |
| modulation | 164 | Bubble Vibrato | mono | 526 | 6426 | 5722 | 431 | 431 | min, bools off | 9/9 |  |
| modulation | 295 | Deluxe Phaser | stereo | 520 | 9509 | 6233 | 469 | 469 | random 3 | 9/9 |  |
| modulation | 467 | Phaser | legacy stereo | 520 |  | 5549 | 418 | 418 | factory, no signal | 9/9 |  |
| modulation | 154 | 70s Chorus | mono | 519 | 6566 | 6077 | 458 | 458 | random 3 | 9/9 |  |
| modulation | 458 | Bias Tremolo | legacy stereo | 500 |  | 5172 | 390 | 390 | min, bools off | 9/9 |  |
| modulation | 473 | Tri Chorus | legacy stereo | 500 |  | 6248 | 471 | 471 | min, bools off | 9/9 |  |
| modulation | 603 | Retro Reel | mono | 500 |  | 5402 | 407 | 407 | factory, no signal | 7/7 |  |
| modulation | 624 | Tape Eater | legacy mono | 500 |  | 4979 | 375 | 375 | factory, no signal | 7/7 |  |
| modulation | 658 | Warble Matic | legacy mono | 500 |  | 4615 | 348 | 348 | factory, no signal | 9/9 |  |
| modulation | 659 | Random S&H | legacy mono | 500 |  | 4342 | 327 | 327 | factory, no signal | 9/9 |  |
| modulation | 686 | 4-Voice Chorus | stereo | 500 |  | 7150 | 538 | 500 | max, bools on | 9/9 | load above Line 6 cost |
| modulation | 172 | Ubiquitous Vibe | stereo | 467 | 5140 | 4613 | 348 | 348 | min, bools on | 9/9 |  |
| modulation | 462 | Jet Flanger | legacy stereo | 450 |  | 5341 | 402 | 402 | min, bools off | 9/9 |  |
| modulation | 456 | Analog Flanger | legacy stereo | 400 |  | 4238 | 319 | 319 | max, bools on | 9/9 |  |
| modulation | 459 | Dimension | legacy stereo | 400 |  | 4509 | 340 | 340 | max, bools on | 9/9 |  |
| modulation | 469 | Ring Modulator | legacy stereo | 400 |  | 4498 | 339 | 339 | min, bools on | 9/9 |  |
| modulation | 559 | Pebble Phaser | mono | 400 |  | 7789 | 587 | 400 | max, bools on | 9/9 | load above Line 6 cost |
| modulation | 685 | 4-Voice Chorus | mono | 400 |  | 5284 | 398 | 400 | random 2 | 9/9 |  |
| modulation | 304 | Dynamix Flanger | mono | 390 |  | 7203 | 542 | 390 | factory | 9/9 | load above Line 6 cost |
| modulation | 171 | Script Mod Phase | stereo | 352 | 4128 | 3513 | 265 | 265 | random 2 | 9/9 |  |
| modulation | 178 | 60s Bias Trem | stereo | 351 | 5866 | 3498 | 264 | 264 | random 2 | 9/9 |  |
| modulation | 319 | Harmonic Tremolo | stereo | 350 | 4687 | 5793 | 436 | 350 | random 2 | 9/9 | load above Line 6 cost |
| modulation | 465 | Panner | legacy stereo | 350 |  | 2302 | 174 | 174 | max, bools off | 9/9 |  |
| modulation | 684 | FlexoVibe | stereo | 350 |  | 4305 | 324 | 324 | random 3 | 9/9 |  |
| modulation | 173 | AM Ring Mod | stereo | 346 |  | 3494 | 263 | 263 | max, bools on | 9/9 |  |
| modulation | 155 | Chorus | mono | 337 | 3772 | 3654 | 275 | 275 | factory, no signal | 9/9 |  |
| modulation | 464 | Panned Phaser | legacy stereo | 320 |  | 3475 | 262 | 262 | max, bools on | 9/9 |  |
| modulation | 294 | Deluxe Phaser | mono | 305 |  | 3760 | 283 | 305 | random 3 | 9/9 |  |
| modulation | 460 | Dual Phaser | legacy stereo | 300 |  | 2966 | 224 | 224 | max, bools on | 9/9 |  |
| modulation | 463 | Opto Tremolo | legacy stereo | 300 |  | 2724 | 205 | 205 | min, bools off | 9/9 |  |
| modulation | 474 | U-Vibe | legacy mono | 300 | 3726 | 3169 | 239 | 239 | factory, no signal | 9/9 |  |
| modulation | 660 | Sweeper | legacy stereo | 300 |  | 2116 | 160 | 160 | random 2 | 9/9 |  |
| modulation | 160 | Ubiquitous Vibe | mono | 294 | 4028 | 2547 | 192 | 192 | factory, no signal | 9/9 |  |
| modulation | 472 | Script Phase | legacy stereo | 275 | 3018 | 4316 | 325 | 275 | min, bools on | 9/9 | load above Line 6 cost |
| modulation | 455 | Analog Chorus | legacy stereo | 270 |  | 5676 | 428 | 270 | random 1 | 9/9 | load above Line 6 cost |
| modulation | 161 | AM Ring Mod | mono | 252 |  | 2468 | 186 | 186 | factory, no signal | 9/9 |  |
| modulation | 318 | Harmonic Tremolo | mono | 250 |  | 2588 | 195 | 195 | factory, no signal | 9/9 |  |
| modulation | 683 | FlexoVibe | mono | 250 |  | 2398 | 181 | 181 | factory, no signal | 9/9 |  |
| modulation | 468 | Pitch Vibrato | legacy mono | 245 |  | 3415 | 257 | 245 | min, bools off | 9/9 |  |
| modulation | 159 | Script Mod Phase | mono | 229 | 2231 | 2462 | 186 | 186 | max, bools off | 9/9 |  |
| modulation | 162 | 60s Bias Trem | mono | 229 | 2490 | 2425 | 183 | 183 | random 2 | 9/9 |  |
| modulation | 179 | Optical Trem | stereo | 223 | 4139 | 2209 | 167 | 167 | random 2 | 9/9 |  |
| modulation | 466 | Pattern Tremolo | legacy stereo | 200 |  | 2032 | 153 | 153 | factory, no signal | 9/9 |  |
| modulation | 293 | Tremolo/Autopan | stereo | 195 | 1623 | 3501 | 264 | 195 | max, bools on | 9/9 | load above Line 6 cost |
| modulation | 163 | Optical Trem | mono | 171 | 1340 | 721 | 55 | 55 | factory, no signal | 9/9 |  |
| modulation | 391 | Bleat Chop Trem | stereo | 170 | 2758 | 1725 | 130 | 130 | factory, no signal | 9/9 |  |
| modulation | 292 | Tremolo | mono | 145 | 1797 | 704 | 53 | 53 | min, bools on | 9/9 |  |
| modulation | 390 | Bleat Chop Trem | mono | 120 |  | 1781 | 134 | 120 | factory, no signal | 9/9 |  |
| delay | 613 | Poly Sustain | mono | 4000 |  | 52325 | 3937 | 3937 | min, bools on | 9/9 |  |
| delay | 628 | Heliosphere | stereo | 2200 |  | 28191 | 2121 | 2121 | max, bools off | 9/9 |  |
| delay | 395 | Cosmos Echo | stereo | 1920 | 27007 | 24173 | 1819 | 1819 | random 2 | 9/9 |  |
| delay | 630 | ADT | stereo | 1800 |  | 20895 | 1573 | 1573 | factory, no signal | 7/7 |  |
| delay | 87 | Harmony Delay | stereo | 1348 | 16622 | 15134 | 1139 | 1139 | random 1 | 9/9 |  |
| delay | 334 | Pitch Echo | stereo | 1260 | 20191 | 18173 | 1368 | 1260 | factory | 9/9 | load above Line 6 cost |
| delay | 83 | Adriatic Delay | stereo | 1236 | 15756 | 13950 | 1050 | 1050 | max, bools on | 9/9 |  |
| delay | 627 | Heliosphere | mono | 1200 |  | 13301 | 1001 | 1001 | random 1 | 9/9 |  |
| delay | 94 | Transistor Tape | stereo | 1166 | 12965 | 14005 | 1054 | 1054 | random 1 | 9/9 |  |
| delay | 405 | Echo Platter | legacy stereo | 1150 |  | 12315 | 927 | 927 | factory | 9/9 |  |
| delay | 89 | Multitap 4 | stereo | 1147 |  | 13184 | 992 | 992 | min, bools off | 9/9 |  |
| delay | 346 | Adriatic Swell | stereo | 1120 |  | 17790 | 1339 | 1120 | random 2 | 9/9 | load above Line 6 cost |
| delay | 411 | Sweep Echo | legacy stereo | 1100 |  | 13230 | 996 | 996 | factory, no signal | 9/9 |  |
| delay | 412 | Tape Echo | legacy stereo | 1100 |  | 14685 | 1105 | 1100 | factory, no signal | 9/9 |  |
| delay | 413 | Tube Echo | legacy stereo | 1100 | 16115 | 14592 | 1098 | 1100 | random 2 | 9/9 |  |
| delay | 629 | ADT | mono | 1100 |  | 12194 | 918 | 918 | factory, no signal | 7/7 |  |
| delay | 394 | Cosmos Echo | mono | 1060 | 13936 | 11828 | 890 | 890 | factory | 9/9 |  |
| delay | 86 | Elephant Man | stereo | 1057 | 16849 | 13062 | 983 | 983 | min, bools off | 9/9 |  |
| delay | 609 | Euclidean Delay | stereo | 1050 |  | 12421 | 935 | 935 | factory | 9/9 |  |
| delay | 612 | Euclidean Delay | mono | 1050 |  | 10641 | 801 | 801 | max, bools on | 9/9 |  |
| delay | 84 | Bucket Brigade | stereo | 1045 | 14858 | 14043 | 1057 | 1045 | min, bools off | 9/9 |  |
| delay | 407 | Multi-Head | legacy stereo | 1000 |  | 15733 | 1184 | 1000 | random 1 | 9/9 | load above Line 6 cost |
| delay | 615 | Glitch Delay | stereo | 1000 |  | 11401 | 858 | 858 | max, bools on | 9/9 |  |
| delay | 93 | Sweep Echo | stereo | 907 |  | 14486 | 1090 | 907 | factory, no signal | 9/9 | load above Line 6 cost |
| delay | 632 | Crisscross | stereo | 900 | 11427 | 9923 | 747 | 747 | random 3 | 9/9 |  |
| delay | 631 | Crisscross | mono | 800 |  | 10594 | 798 | 800 | random 3 | 9/9 |  |
| delay | 348 | Vintage Swell | stereo | 730 | 12453 | 10974 | 826 | 730 | min, bools on | 9/9 | load above Line 6 cost |
| delay | 333 | Pitch Echo | mono | 720 | 11265 | 8754 | 659 | 659 | random 3 | 9/9 |  |
| delay | 332 | Vintage Digital | stereo | 714 | 11073 | 10346 | 779 | 714 | max, bools on | 9/9 | load above Line 6 cost |
| delay | 286 | Reverse Delay | stereo | 700 | 11306 | 9739 | 733 | 700 | min, bools off | 9/9 | load above Line 6 cost |
| delay | 287 | Dual Delay | stereo | 700 | 8977 | 8035 | 605 | 605 | factory, no signal | 9/9 |  |
| delay | 400 | Analog w/Mod | legacy stereo | 675 |  | 10899 | 821 | 675 | random 1 | 9/9 | load above Line 6 cost |
| delay | 399 | Analog Echo | legacy stereo | 660 |  | 10621 | 800 | 660 | min, bools off | 9/9 | load above Line 6 cost |
| delay | 75 | Adriatic Delay | mono | 655 | 9177 | 6482 | 488 | 488 | factory, no signal | 9/9 |  |
| delay | 90 | Multitap 6 | stereo | 650 |  | 8744 | 658 | 650 | random 2 | 9/9 |  |
| delay | 489 | Multi Pass | stereo | 650 | 10905 | 10905 | 821 | 650 | factory, no signal | 9/9 | load above Line 6 cost |
| delay | 614 | Glitch Delay | mono | 650 |  | 7062 | 532 | 532 | max, bools on | 9/9 |  |
| delay | 634 | Tesselator | stereo | 650 |  | 8547 | 644 | 650 | min, bools on | 9/9 |  |
| delay | 640 | Ratchet | stereo | 650 |  | 8200 | 617 | 617 | random 1 | 9/9 |  |
| delay | 345 | Adriatic Swell | mono | 640 |  | 8941 | 673 | 640 | random 1 | 9/9 | load above Line 6 cost |
| delay | 88 | Mod/Chorus Echo | stereo | 628 | 8642 | 7976 | 601 | 601 | factory, no signal | 9/9 |  |
| delay | 82 | Transistor Tape | mono | 619 | 6722 | 5604 | 422 | 422 | factory, no signal | 9/9 |  |
| delay | 78 | Elephant Man | mono | 602 |  | 7571 | 570 | 570 | min, bools off | 9/9 |  |
| delay | 401 | Auto-Volume Echo | legacy stereo | 580 |  | 7702 | 580 | 580 | random 2 | 9/9 |  |
| delay | 76 | Bucket Brigade | mono | 564 | 7188 | 5899 | 444 | 444 | min, bools off | 9/9 |  |
| delay | 488 | Multi Pass | mono | 550 |  | 8926 | 672 | 550 | min, bools on | 9/9 | load above Line 6 cost |
| delay | 623 | Bubble Echo | legacy mono | 500 |  | 5323 | 401 | 401 | factory, no signal | 9/9 |  |
| delay | 633 | Tesselator | mono | 500 | 5734 | 4621 | 348 | 348 | min, bools off | 9/9 |  |
| delay | 639 | Ratchet | mono | 500 |  | 4928 | 371 | 371 | min, bools off | 9/9 |  |
| delay | 661 | Phaze Eko | legacy mono | 500 |  | 4728 | 356 | 356 | factory, no signal | 9/9 |  |
| delay | 81 | Sweep Echo | mono | 478 | 7034 | 7173 | 540 | 478 | random 3 | 9/9 | load above Line 6 cost |
| delay | 403 | Dig w/Mod | legacy stereo | 470 |  | 5718 | 431 | 431 | factory, no signal | 9/9 |  |
| delay | 406 | Lo Res | legacy stereo | 459 |  | 7834 | 590 | 459 | max, bools on | 9/9 | load above Line 6 cost |
| delay | 92 | Simple Delay | stereo | 455 | 5041 | 5036 | 379 | 379 | factory, no signal | 9/9 |  |
| delay | 402 | Digital | legacy stereo | 450 | 6118 | 5574 | 420 | 420 | factory, no signal | 9/9 |  |
| delay | 410 | Stereo | legacy stereo | 450 |  | 5825 | 439 | 450 | random 2 | 9/9 |  |
| delay | 85 | Ducked Delay | stereo | 448 | 8464 | 6188 | 466 | 448 | factory | 9/9 |  |
| delay | 91 | Ping Pong | stereo | 409 | 4804 | 5757 | 434 | 409 | random 1 | 9/9 |  |
| delay | 347 | Vintage Swell | mono | 405 |  | 5918 | 446 | 405 | min, bools on | 9/9 | load above Line 6 cost |
| delay | 285 | Reverse Delay | mono | 400 | 5618 | 5088 | 383 | 400 | max, bools on | 9/9 |  |
| delay | 409 | Reverse | legacy mono | 400 |  | 5189 | 391 | 400 | max, bools on | 9/9 |  |
| delay | 331 | Vintage Digital | mono | 393 | 4659 | 4317 | 325 | 325 | min, bools on | 9/9 |  |
| delay | 404 | Dynamic | legacy stereo | 390 | 7660 | 4277 | 322 | 322 | max, bools on | 9/9 |  |
| delay | 79 | Mod/Chorus Echo | mono | 332 | 4284 | 4020 | 303 | 303 | factory, no signal | 9/9 |  |
| delay | 80 | Simple Delay | mono | 332 | 2497 | 3410 | 257 | 257 | max, bools on | 9/9 |  |
| delay | 408 | Ping Pong | legacy stereo | 330 |  | 5075 | 382 | 330 | factory | 9/9 | load above Line 6 cost |
| delay | 77 | Ducked Delay | mono | 286 | 3594 | 3097 | 234 | 234 | factory, no signal | 9/9 |  |
| reverb | 767 | Nonlinear | stereo | 2550 |  | 31703 | 2386 | 2386 | max, bools off | 9/9 |  |
| reverb | 766 | Nonlinear | mono | 2300 | 34957 | 27971 | 2105 | 2300 | factory, no signal | 2/2 | factory knobs only |
| reverb | 780 | Dynamic Bloom | mono | 2100 | 29946 | 28141 | 2118 | 2100 | factory, no signal | 7/7 |  |
| reverb | 781 | Dynamic Bloom | stereo | 2100 |  | 28628 | 2154 | 2100 | random 1 | 7/7 | load above Line 6 cost |
| reverb | 637 | Shimmer | mono | 1800 |  | 24515 | 1845 | 1800 | factory | 9/9 | load above Line 6 cost |
| reverb | 638 | Shimmer | stereo | 1800 |  | 24902 | 1874 | 1800 | factory | 9/9 | load above Line 6 cost |
| reverb | 635 | Dynamic Plate | mono | 1650 |  | 20222 | 1522 | 1522 | factory | 7/7 |  |
| reverb | 636 | Dynamic Plate | stereo | 1650 | 24258 | 20751 | 1562 | 1562 | factory, no signal | 7/7 |  |
| reverb | 607 | Hot Springs | mono | 1600 | 24336 | 17841 | 1343 | 1343 | random 3 | 7/7 |  |
| reverb | 608 | Hot Springs | stereo | 1600 | 24045 | 18224 | 1372 | 1372 | factory, no signal | 7/7 |  |
| reverb | 656 | Dynamic Room | mono | 1550 |  | 19960 | 1502 | 1502 | min, bools off | 7/7 |  |
| reverb | 657 | Dynamic Room | stereo | 1550 | 21413 | 20493 | 1542 | 1550 | factory, no signal | 7/7 |  |
| reverb | 610 | Dynamic Hall | stereo | 1450 | 20545 | 20048 | 1509 | 1450 | factory, no signal | 7/7 | load above Line 6 cost |
| reverb | 611 | Dynamic Hall | mono | 1450 | 20400 | 22108 | 1664 | 1450 | random 3 | 7/7 | load above Line 6 cost |
| reverb | 495 | Double Tank | stereo | 1425 | 21499 | 18984 | 1429 | 1425 | factory, no signal | 7/7 |  |
| reverb | 494 | Double Tank | mono | 1375 |  | 18793 | 1414 | 1375 | random 1 | 7/7 | load above Line 6 cost |
| reverb | 248 | Spring | legacy stereo | 1350 | 27136 | 18571 | 1398 | 1350 | factory, no signal | 7/7 | load above Line 6 cost |
| reverb | 238 | '63 Spring | legacy stereo | 1338 | 25616 | 18524 | 1394 | 1338 | factory, no signal | 7/7 | load above Line 6 cost |
| reverb | 492 | Ganymede | stereo | 1325 | 18550 | 18453 | 1389 | 1325 | min, bools off | 7/7 | load above Line 6 cost |
| reverb | 493 | Searchlights | stereo | 1300 | 21452 | 19723 | 1484 | 1300 | factory, no signal | 7/7 | load above Line 6 cost |
| reverb | 498 | Plateaux | stereo | 1250 | 17993 | 15745 | 1185 | 1185 | random 3 | 7/7 |  |
| reverb | 499 | Searchlights | mono | 1250 |  | 18465 | 1390 | 1250 | random 1 | 7/7 | load above Line 6 cost |
| reverb | 713 | Dynamic Ambience | stereo | 1050 | 16257 | 13905 | 1047 | 1050 | factory, no signal | 7/7 |  |
| reverb | 245 | Particle Verb | legacy stereo | 1036 | 15111 | 13979 | 1052 | 1036 | factory, no signal | 7/7 |  |
| reverb | 491 | Glitz | stereo | 1025 | 15663 | 14985 | 1128 | 1025 | max, bools off | 9/9 | load above Line 6 cost |
| reverb | 497 | Plateaux | mono | 1000 | 14414 | 12836 | 966 | 966 | min, bools off | 7/7 |  |
| reverb | 712 | Dynamic Ambience | mono | 1000 | 14470 | 13588 | 1023 | 1000 | random 1 | 7/7 |  |
| reverb | 490 | Glitz | mono | 850 |  | 11068 | 833 | 850 | factory | 9/9 |  |
| reverb | 239 | Cave | legacy stereo | 793 | 10540 | 8073 | 608 | 608 | factory, no signal | 7/7 |  |
| reverb | 240 | Chamber | legacy stereo | 793 | 9318 | 8168 | 615 | 615 | factory, no signal | 7/7 |  |
| reverb | 241 | Ducking | legacy stereo | 793 |  | 10359 | 780 | 793 | factory | 7/7 |  |
| reverb | 242 | Echo | legacy stereo | 793 | 9342 | 8013 | 603 | 603 | factory, no signal | 7/7 |  |
| reverb | 243 | Hall | legacy stereo | 793 | 9287 | 9902 | 745 | 745 | random 3 | 7/7 |  |
| reverb | 244 | Octo | legacy stereo | 793 | 9814 | 9689 | 729 | 729 | factory, no signal | 7/7 |  |
| reverb | 246 | Plate | legacy stereo | 793 | 10290 | 8234 | 620 | 620 | factory, no signal | 7/7 |  |
| reverb | 247 | Room | legacy stereo | 793 | 9705 | 8225 | 619 | 619 | factory, no signal | 7/7 |  |
| reverb | 249 | Tile | legacy stereo | 793 |  | 8178 | 616 | 616 | factory | 7/7 |  |
| reverb | 496 | Ganymede | mono | 750 | 10430 | 9592 | 722 | 722 | factory, no signal | 7/7 |  |
| pitch | 573 | Poly Pitch | mono | 4000 |  | 51867 | 3903 | 3903 | random 3 | 9/9 |  |
| pitch | 575 | Poly Wham | mono | 4000 |  | 50792 | 3822 | 3822 | max, bools off | 7/7 |  |
| pitch | 620 | 12-String | mono | 3800 | 54515 | 47505 | 3575 | 3575 | max, bools off | 7/7 |  |
| pitch | 574 | Poly Capo | mono | 3600 |  | 45406 | 3417 | 3417 | random 2 | 7/7 |  |
| pitch | 299 | Dual Pitch | stereo | 1400 | 23814 | 21613 | 1627 | 1400 | random 2 | 7/7 | load above Line 6 cost |
| pitch | 259 | 3 OSC Synth | stereo | 1360 |  | 20548 | 1546 | 1360 | factory | 2/2 | load above Line 6 cost |
| pitch | 185 | Twin Harmony | stereo | 1280 |  | 20970 | 1578 | 1280 | min, bools off | 7/7 | load above Line 6 cost |
| pitch | 297 | Simple Pitch | stereo | 1000 |  | 14467 | 1089 | 1000 | factory | 7/7 | load above Line 6 cost |
| pitch | 718 | Boctaver | stereo | 800 |  | 6099 | 459 | 459 | random 3 | 7/7 |  |
| pitch | 373 | 4 OSC Generator | stereo | 750 |  | 13078 | 984 | 750 | max, bools off | 9/9 | load above Line 6 cost |
| pitch | 379 | 4 OSC Generator | mono | 750 |  | 11560 | 870 | 750 | max, bools off | 9/9 | load above Line 6 cost |
| pitch | 377 | 3 Note Generator | mono | 725 |  | 10533 | 793 | 725 | max, bools on | 9/9 | load above Line 6 cost |
| pitch | 378 | 3 Note Generator | stereo | 725 |  | 10830 | 815 | 725 | max, bools off | 9/9 | load above Line 6 cost |
| pitch | 298 | Dual Pitch | mono | 710 |  | 11820 | 890 | 710 | min, bools off | 7/7 | load above Line 6 cost |
| pitch | 641 | Buzz Wave | legacy mono | 700 |  | 7472 | 563 | 563 | random 2 | 7/7 |  |
| pitch | 642 | Double Bass | legacy mono | 700 |  | 7167 | 540 | 540 | factory | 7/7 |  |
| pitch | 643 | Rez Synth | legacy mono | 700 |  | 7176 | 540 | 540 | random 2 | 7/7 |  |
| pitch | 644 | Saturn 5 RingMod | legacy mono | 700 |  | 7181 | 541 | 541 | random 1 | 7/7 |  |
| pitch | 645 | Seismik Synth | legacy mono | 700 |  | 8970 | 675 | 700 | random 3 | 7/7 |  |
| pitch | 646 | Analog Synth | legacy mono | 700 |  | 8056 | 607 | 607 | factory, no signal | 7/7 |  |
| pitch | 647 | Synth FX | legacy mono | 700 |  | 7341 | 553 | 553 | factory | 7/7 |  |
| pitch | 648 | Synth Harmony | legacy mono | 700 |  | 7352 | 554 | 554 | random 1 | 7/7 |  |
| pitch | 649 | Synth Lead | legacy mono | 700 |  | 7453 | 561 | 561 | factory | 7/7 |  |
| pitch | 650 | String Theory | legacy mono | 700 |  | 7356 | 554 | 554 | random 3 | 7/7 |  |
| pitch | 183 | Twin Harmony | mono | 660 | 11463 | 10174 | 766 | 660 | min, bools off | 7/7 | load above Line 6 cost |
| pitch | 184 | Pitch Wham | stereo | 660 |  | 12152 | 915 | 660 | random 1 | 7/7 | load above Line 6 cost |
| pitch | 439 | Growler | legacy mono | 600 | 8049 | 6843 | 515 | 515 | max, bools on | 9/9 |  |
| pitch | 447 | Synth String | legacy mono | 600 | 8026 | 7746 | 583 | 600 | max, bools off | 9/9 |  |
| pitch | 437 | Attack Synth | legacy mono | 550 |  | 5293 | 399 | 399 | max, bools off | 7/7 |  |
| pitch | 475 | Smart Harmony | legacy mono | 550 |  | 5883 | 443 | 443 | random 1 | 7/7 |  |
| pitch | 296 | Simple Pitch | mono | 530 | 9064 | 7042 | 530 | 530 | random 3 | 7/7 |  |
| pitch | 414 | Bass Octaver | legacy mono | 500 | 7256 | 5836 | 440 | 440 | factory | 7/7 |  |
| pitch | 446 | Synth O Matic | legacy mono | 500 |  | 4775 | 360 | 360 | random 3 | 7/7 |  |
| pitch | 182 | Pitch Wham | mono | 459 | 8029 | 6846 | 516 | 459 | min, bools off | 7/7 | load above Line 6 cost |
| pitch | 700 | Boctaver | mono | 400 |  | 3188 | 240 | 240 | factory, no signal | 7/7 |  |
| pitch | 441 | Octi Synth | legacy mono | 300 |  | 4205 | 317 | 300 | max, bools on | 9/9 |  |
| filter | 532 | Asheville Pattrn | stereo | 1275 |  | 13872 | 1044 | 1044 | factory, no signal | 9/9 |  |
| filter | 531 | Asheville Pattrn | mono | 925 |  | 12252 | 922 | 925 | min, bools on | 9/9 |  |
| filter | 438 | Comet Trails | legacy stereo | 700 |  | 7759 | 584 | 584 | random 3 | 9/9 |  |
| filter | 445 | Spin Cycle | legacy stereo | 500 |  | 5925 | 446 | 446 | random 3 | 9/9 |  |
| filter | 444 | Slow Filter | legacy stereo | 475 |  | 7522 | 566 | 475 | max, bools on | 9/9 | load above Line 6 cost |
| filter | 448 | Throbber | legacy stereo | 475 |  | 5696 | 429 | 429 | factory | 9/9 |  |
| filter | 449 | Tron Down | legacy stereo | 459 | 6000 | 8334 | 628 | 459 | max, bools on | 9/9 | load above Line 6 cost |
| filter | 450 | Tron Up | legacy stereo | 459 |  | 5290 | 399 | 399 | min, bools off | 9/9 |  |
| filter | 440 | Obi Wah | legacy stereo | 450 | 7439 | 4852 | 366 | 366 | factory, no signal | 9/9 |  |
| filter | 443 | Seeker | legacy stereo | 440 | 5773 | 5044 | 380 | 380 | factory, no signal | 9/9 |  |
| filter | 301 | Autofilter | stereo | 425 |  | 2852 | 215 | 215 | random 2 | 9/9 |  |
| filter | 442 | Q Filter | legacy stereo | 400 |  | 4479 | 337 | 337 | min, bools off | 7/7 |  |
| filter | 451 | Voice Box | legacy mono | 300 |  | 4460 | 336 | 300 | random 3 | 9/9 | load above Line 6 cost |
| filter | 452 | V Tron | legacy mono | 300 |  | 3111 | 235 | 235 | max, bools on | 9/9 |  |
| filter | 300 | Autofilter | mono | 280 | 2071 | 1655 | 125 | 125 | factory, no signal | 9/9 |  |
| filter | 139 | Mutant Filter | stereo | 263 |  | 2811 | 212 | 212 | random 3 | 9/9 |  |
| filter | 140 | Mystery Filter | stereo | 261 |  | 2744 | 207 | 207 | random 1 | 7/7 |  |
| filter | 138 | Mystery Filter | mono | 181 | 2194 | 1585 | 120 | 120 | factory, no signal | 7/7 |  |
| filter | 137 | Mutant Filter | mono | 179 |  | 1751 | 132 | 132 | random 1 | 9/9 |  |
| wah | 813 | Teardrop Bass Q | mono | 300 |  | 2031 | 153 | 153 | factory, no signal | 7/7 |  |
| wah | 814 | Teardrop Bass Q | mono | 300 |  | 2780 | 210 | 210 | factory, no signal | 7/7 |  |
| wah | 275 | Chrome Custom | stereo | 299 |  | 2910 | 219 | 219 | factory, no signal | 7/7 |  |
| wah | 276 | Chrome | stereo | 299 |  | 2967 | 224 | 224 | factory, no signal | 7/7 |  |
| wah | 277 | Colorful | stereo | 299 |  | 2879 | 217 | 217 | factory, no signal | 7/7 |  |
| wah | 278 | Conductor | stereo | 299 |  | 2852 | 215 | 215 | factory, no signal | 7/7 |  |
| wah | 279 | Fassel | stereo | 299 |  | 4309 | 325 | 299 | min, bools off | 7/7 | load above Line 6 cost |
| wah | 280 | Teardrop 310 | stereo | 299 |  | 6076 | 458 | 299 | factory, no signal | 7/7 | load above Line 6 cost |
| wah | 281 | Throaty | stereo | 299 |  | 2468 | 186 | 186 | random 3 | 7/7 |  |
| wah | 282 | UK Wah 846 | stereo | 299 |  | 6165 | 464 | 299 | factory | 7/7 | load above Line 6 cost |
| wah | 283 | Vetta Wah | stereo | 299 |  | 2459 | 186 | 186 | random 2 | 7/7 |  |
| wah | 284 | Weeper | stereo | 299 |  | 4429 | 334 | 299 | random 3 | 7/7 | load above Line 6 cost |
| wah | 270 | Teardrop 310 | mono | 285 | 4219 | 3274 | 247 | 247 | random 1 | 7/7 |  |
| wah | 272 | UK Wah 846 | mono | 285 | 4233 | 3244 | 245 | 245 | random 2 | 7/7 |  |
| wah | 265 | Chrome Custom | mono | 128 |  | 1993 | 150 | 128 | random 3 | 7/7 |  |
| wah | 266 | Chrome | mono | 128 | 1131 | 982 | 74 | 74 | factory, no signal | 7/7 |  |
| wah | 267 | Colorful | mono | 128 | 1114 | 974 | 74 | 74 | factory, no signal | 7/7 |  |
| wah | 268 | Conductor | mono | 128 | 1062 | 831 | 63 | 63 | factory, no signal | 7/7 |  |
| wah | 269 | Fassel | mono | 128 | 3036 | 3705 | 279 | 128 | random 1 | 7/7 | load above Line 6 cost |
| wah | 271 | Throaty | mono | 128 | 1455 | 1036 | 78 | 78 | random 3 | 7/7 |  |
| wah | 273 | Vetta Wah | mono | 128 |  | 3636 | 274 | 128 | factory, no signal | 7/7 | load above Line 6 cost |
| wah | 274 | Weeper | mono | 128 | 1342 | 1013 | 77 | 77 | max, bools off | 7/7 |  |
| cab | 45 | 1x12 Blue Bell | legacy single | 720 |  | 8462 | 637 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 46 | 1x12 Celest 12H | legacy single | 720 |  | 8445 | 636 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 47 | 1x12 Field Coil | legacy single | 720 |  | 8509 | 641 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 48 | 1x12 Lead 80 | legacy single | 720 |  | 8480 | 639 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 49 | 1x12 US Deluxe | legacy single | 720 |  | 8493 | 640 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 50 | 1x15 Ampeg B-15 | legacy single | 720 |  | 8149 | 614 | 720 | factory | 2/2 | factory knobs only |
| cab | 51 | Soup Pro Ellipse | legacy single | 720 |  | 8458 | 637 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 52 | 1x8 Small Tweed | legacy single | 720 |  | 8510 | 641 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 53 | 2x12 Blue Bell | legacy single | 720 |  | 8465 | 637 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 54 | 2x12 Double C12N | legacy single | 720 |  | 8254 | 621 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 55 | 2x12 Interstate | legacy single | 720 |  | 10251 | 772 | 720 | factory, no signal | 2/2 | load above Line 6 cost |
| cab | 56 | 2x12 Jazz Rivet | legacy single | 720 |  | 9754 | 734 | 720 | factory, no signal | 2/2 |  |
| cab | 57 | 2x12 Mail C12Q | legacy single | 720 |  | 8306 | 625 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 58 | 2x12 Silver Bell | legacy single | 720 |  | 8660 | 652 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 59 | 2x15 Brute | legacy single | 720 |  | 8659 | 652 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 60 | 4x10 Ampeg HLF | legacy single | 720 |  | 8631 | 650 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 61 | 4x10 Tweed P10R | legacy single | 720 |  | 8313 | 626 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 62 | 4x12 1960 T75 | legacy single | 720 |  | 8568 | 645 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 63 | 4x12 Blackback30 | legacy single | 720 |  | 8649 | 651 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 64 | 4x12 Cali V30 | legacy single | 720 |  | 8406 | 633 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 65 | 4x12 Greenback20 | legacy single | 720 |  | 8394 | 632 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 66 | 4x12 Greenback25 | legacy single | 720 |  | 8483 | 639 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 67 | 4x12 Mandarin EM | legacy single | 720 |  | 8637 | 650 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 68 | 4x12 SoloLead EM | legacy single | 720 |  | 8304 | 625 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 69 | 4x12 Uber T75 | legacy single | 720 |  | 8549 | 644 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 70 | 4x12 Uber V30 | legacy single | 720 |  | 8666 | 653 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 71 | 4x12 WhoWatt 100 | legacy single | 720 |  | 8546 | 643 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 72 | 4x12 XXL V30 | legacy single | 720 |  | 8667 | 653 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 73 | 6x10 Cali Power | legacy single | 720 |  | 8513 | 641 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 74 | 8x10 Ampeg SVT E | legacy single | 720 |  | 8592 | 647 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 355 | 1x12 Cali EXT | legacy single | 720 |  | 8665 | 652 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 356 | 1x12 Cali IV | legacy single | 720 |  | 8681 | 654 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 357 | 1x12 Del Sol | legacy single | 720 |  | 8511 | 641 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 358 | 2x12 Match G25 | legacy single | 720 |  | 8661 | 652 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 359 | 2x12 Match H30 | legacy single | 720 |  | 10668 | 803 | 720 | factory, no signal | 2/2 | load above Line 6 cost |
| cab | 360 | 1x18 Del Sol | legacy single | 720 |  | 8297 | 625 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 366 | 1x18 Woody Blue | legacy single | 720 |  | 8412 | 633 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 551 | 1x12 Fullerton | legacy single | 720 |  | 9126 | 687 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 552 | 1x12 Grammatico | legacy single | 720 |  | 8221 | 619 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 589 | 1x10 US Princess | legacy single | 720 |  | 8322 | 627 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 590 | 1x12 US Princess | legacy single | 720 |  | 8295 | 625 | 720 | factory, no signal | 2/2 | factory knobs only |
| cab | 687 | 2x12 Jazz Rivet | single | 250 | 2563 | 2866 | 216 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 688 | 2x12 Mail C12Q | single | 250 | 2952 | 2744 | 207 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 689 | 2x12 Mandarin30 | single | 250 | 2722 | 2834 | 214 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 690 | 4x12 1960A T75 | single | 250 | 2627 | 2547 | 192 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 691 | 4x12 Blackback30 | single | 250 | 3101 | 2696 | 203 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 692 | 4x12 Brit V30 | single | 250 | 2932 | 2738 | 206 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 693 | 4x12 Cali V30 | single | 250 | 2949 | 4692 | 354 | 250 | factory | 2/2 | load above Line 6 cost |
| cab | 694 | 4x12 Mandarin EM | single | 250 | 2919 | 2972 | 224 | 250 | factory | 2/2 | factory knobs only |
| cab | 695 | 4x12 MOO)))N T75 | single | 250 | 3034 | 2485 | 187 | 250 | factory | 2/2 | factory knobs only |
| cab | 696 | 4x12 Uber T75 | single | 250 | 3041 | 2987 | 225 | 250 | factory | 2/2 |  |
| cab | 697 | 4x12 Uber V30 | single | 250 | 2577 | 2959 | 223 | 250 | factory | 2/2 | factory knobs only |
| cab | 698 | 4x12 XXL V30 | single | 250 | 2941 | 2687 | 203 | 250 | factory | 2/2 | factory knobs only |
| cab | 699 | 1x12 Grammatico | single | 250 | 2940 | 2993 | 226 | 250 | factory | 2/2 |  |
| cab | 701 | 2x12 Blue Bell | single | 250 | 3043 | 3100 | 234 | 250 | factory | 2/2 |  |
| cab | 709 | 1x12 US Deluxe | single | 250 | 2666 | 2997 | 226 | 250 | factory | 2/2 |  |
| cab | 710 | 2x12 Double C12N | single | 250 | 2774 | 2972 | 224 | 250 | factory | 2/2 | factory knobs only |
| cab | 711 | 4x10 Tweed P10R | single | 250 | 4849 | 2941 | 222 | 250 | factory | 2/2 | factory knobs only |
| cab | 714 | 4x12 Greenback25 | single | 250 | 2989 | 2683 | 202 | 250 | factory | 2/2 | factory knobs only |
| cab | 715 | 2x15 Brute | single | 250 | 2679 | 3092 | 233 | 250 | factory | 2/2 |  |
| cab | 716 | 8x10 SVT AV | single | 250 | 2743 | 2999 | 226 | 250 | factory | 2/2 |  |
| cab | 717 | 1x10 US Princess | single | 250 | 2718 | 2953 | 223 | 250 | factory | 2/2 | factory knobs only |
| cab | 719 | 1x15 Ampeg B-15 | single | 250 | 2705 | 2952 | 223 | 250 | factory | 2/2 | factory knobs only |
| cab | 720 | 4x10 Garden | single | 250 | 2608 | 3075 | 232 | 250 | factory | 2/2 |  |
| cab | 744 | 1x12 Cali EXT | single | 250 | 2722 | 2996 | 226 | 250 | factory | 2/2 |  |
| cab | 750 | 1x12 Blue Bell | single | 250 | 2733 | 2879 | 217 | 250 | factory | 2/2 | factory knobs only |
| cab | 752 | 4x10 Ampeg Pro | single | 250 | 2322 | 3875 | 292 | 250 | factory | 2/2 | load above Line 6 cost |
| cab | 754 | 4x12 Greenback20 | single | 250 | 2362 | 2728 | 206 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 756 | 1x12 Epicenter | single | 250 | 3105 | 2622 | 198 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 758 | 2x12 Silver Bell | single | 250 | 2704 | 2699 | 204 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 769 | 2x12 Match H30 | single | 250 | 2718 | 2732 | 206 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 771 | 2x12 Match G25 | single | 250 | 2340 | 2701 | 204 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 774 | 1x12 Open Cast | single | 250 | 2506 | 2341 | 177 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 776 | 1x12 Open Cream | single | 250 | 2861 | 2808 | 212 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 791 | 4x12 Greenback30 | single | 250 | 2705 | 2683 | 202 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 793 | 2x12 Interstate | single | 250 | 2664 | 2729 | 206 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 795 | Soup Pro Ellipse | single | 250 | 6086 | 2484 | 187 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 797 | 1x12 Fullerton | single | 250 | 3154 | 2726 | 206 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 801 | 1x8 Small Tweed | single | 250 | 2715 | 2721 | 205 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 803 | 1x12 Cali IV | single | 250 | 2790 | 2641 | 199 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 805 | 2x15 US Dripman | single | 250 | 2701 | 2775 | 209 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 807 | 6x10 Cali Power | single | 250 | 2572 | 2448 | 185 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 809 | 4x12 WhoWatt 100 | single | 250 | 2716 | 2840 | 214 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 811 | 4x10 US Super | single | 250 | 2756 | 2774 | 209 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 827 | 4x12 SoloLead EM | single | 250 | 2787 | 2693 | 203 | 250 | factory, no signal | 2/2 | factory knobs only |
| cab | 829 | 4x12 Cartog Guv | single | 250 | 2892 | 6003 | 452 | 250 | factory | 2/2 | load above Line 6 cost |
| cab | 831 | 4x12 Cartog C90 | single | 250 | 2902 | 2759 | 208 | 250 | factory, no signal | 2/2 | factory knobs only |
| volume | 588 | Stereo Imager | stereo | 500 |  | 3843 | 290 | 290 | factory, no signal | 9/9 |  |
| volume | 396 | Stereo Width | stereo | 110 |  | 3353 | 253 | 110 | random 2 | 9/9 | load above Line 6 cost |
| volume | 263 | Pan | stereo | 52 |  | 967 | 73 | 52 | factory, no signal | 4/4 |  |
| volume | 262 | Gain | stereo | 51 |  | 988 | 75 | 51 | factory, no signal | 4/4 |  |
| volume | 264 | Volume Pedal | stereo | 46 | 981 | 1010 | 76 | 46 | factory, no signal | 5/5 | load above Line 6 cost |
| volume | 260 | Gain | mono | 35 | 951 | 923 | 70 | 35 | factory, no signal | 4/4 | load above Line 6 cost |
| volume | 261 | Volume Pedal | mono | 35 | 970 | 954 | 72 | 35 | factory, no signal | 5/5 | load above Line 6 cost |
| send/return | 141 | FX Loop L | mono | 140 |  | 1279 | 97 | 140 | factory, no signal | 2/2 | factory knobs only |
| send/return | 250 | Send L | mono | 140 |  | 1044 | 79 | 79 | factory, no signal | 4/6 |  |
