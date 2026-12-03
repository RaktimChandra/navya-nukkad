# Navya Nukkad

**Khaali do, bhara lo.** A 2-minute walk-in swap for HP Navya, so the second refill is as easy as the first sale.

Team **vortexxx** (SRM Institute of Science and Technology): Raktim Chandra (lead), Nipun Dewangan, Pronov Mazumdar
HP Power Lab 3.0, Round 2 · Track: **HP NAVYA: The 100X Growth Challenge**

**Live prototype:** https://raktimchandra.github.io/navya-nukkad/

> Concept prototype for a student competition. Not an HPCL product. Outlets, people and numbers in the demos are simulated unless a source is cited.

---

## The problem we identified

HPCL wants HP Navya, its 10 kg composite free-trade LPG cylinder, to grow from 1 lakh to 1 crore kitchens in five years. Selling the cylinder is the first step. 100X depends on the **refill**: 1 crore kitchens refilling 3 to 9 times a year is 0.8 to 2.5 lakh refills a day.

- **The door is open.** About 3.1 crore consumers had not completed biometric Aadhaar authentication by 19 Sep 2026, which subsidised refills need from 1 Oct. 17.25 lakh 5 kg free-trade cylinders sold in 26 days of the 2026 crisis, ID only.
- **The cylinder is no longer the moat.** IOCL's Indane XTRALITE NOW is a comparable 10 kg composite at a comparable price, with refills at select outlets, kiranas and supermarkets and 4-hour delivery. IOCL has 42,000+ fuel outlets against HPCL's 25,245.
- **Walk-in exists, yet stays small.** 5 kg cylinders have been sold at petrol pumps since November 2013, and HPCL sells HP Appu at select outlets. Our hypotheses, to be field-tested: stock is invisible, the licence-free limit is 100 kg per sales room with no restock trigger, and distributors earn on delivery rather than on a walk-in swap.

## Initial direction: Navya Nukkad

1. **Refill Radar** predicts the empty day from HP Pay refill history and the see-through wall, and holds a full Navya at the nearest nukkad (opt-out, never forced).
2. **Reserve** in HP Pay or on Instamart, with live stock per outlet, cylinder by cylinder.
3. **Swap in about 2 minutes** at an HP fuel outlet or HP Gas showroom: pickup code, the empty's QR and seal, a tare weight, the full one out. The counter never refills; it only exchanges sealed, plant-filled cylinders.
4. **Distributor of record**: every swap in a territory is credited to its distributor, so walk-in stops taking his delivery income and he becomes the restocker.
5. **Milk-run restock** when a rack falls to 4 full, planned from a city control tower that tracks each cylinder's QR identity.

**Does it fit?** Base case: 1 crore kitchens × 5 refills × 40% walk-in ÷ 365 ÷ 6 swaps a day ≈ 9,100 nukkads, or 29% of HPCL's 31,639 fuel outlets and LPG distributors. Spare rack stock ≈ 91,000 cylinders × ₹2,724 ≈ ₹25 crore. The calculator in the prototype shows the whole range.

**Pilot:** 90 days on Chennai's OMR–GST corridor (IT parks, colleges, migrant workers) with 50 HP outlets, 10 distributors and 20 appointed kiranas.

## What's in this repo

| Path | What it is |
| --- | --- |
| `index.html` | The working prototype: customer app, nukkad counter, city control tower (live simulated day), and the 100X calculator. One self-contained file. |
| `deck/vortexxx_HP-NAVYA_Round2.pptx` | Round 2 submission deck on HPCL's template |
| `video/vortexxx_HP-NAVYA_video.mp4` | 2-minute video pitch |
| `SOURCES.md` | Every external figure with its source |

Run the prototype locally by opening `index.html` in any browser. No build step and no network calls.
