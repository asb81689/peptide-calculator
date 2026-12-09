# Peptide Mixing Helper

*Built with Grok Bot*

A calm, beginner-friendly calculator and walk-through for mixing a peptide vial (reconstitution) and measuring a dose on a U-100 insulin syringe or a standard U-100 pen.

It uses large type, plain words, and a simple three-step flow: enter the vial size, enter the water, enter your desired dose. The answer is shown in big letters, like **“Draw to the 25 line on your syringe.”** or **“Dial your pen to 25 units.”**

This tool does **not** choose a dose for you.

Live demo: https://asb81689.github.io/peptide-calculator/

![Screenshot of the Peptide Mixing Helper, showing the three-step form and a large answer that says “Draw to the 5 line on your syringe.”](screenshot.png)

## Features

- Three clear steps, then a large plain-language answer
- Syringe mode and pen mode
- Concentration in mg/mL, micrograms (mcg) per unit, liquid volume, and how many doses are in the vial
- A picture of the syringe fill, or a pen dose window
- Choice of U-100 1 mL, 0.5 mL, or 0.3 mL syringes, explained in everyday words
- Optional peptide and vial-size drop-downs (60+ commonly sold research peptides, grouped by category). Choosing a vial size only fills the milligrams on the label — it is not a dosing recommendation
- A “How much BAC water?” helper near the water field, with a small table of common water amounts (1, 2, 3, 5, and 10 mL), the resulting strength, and — when a dose is entered — the matching units, plus notes for syringe fit and easy-to-read marks. A “Use this” button fills the water field. This is number conversion only, not a recommendation of how much water to use.
- A “How to type it” example for mcg doses, plus a gentle warning if a mcg value looks like a decimal or an mg value looks unusually large
- A plain-English section on bacteriostatic water versus Hospira bacteriostatic water, with example purchase links
- mcg / mg toggle
- Gentle warnings if a draw does not fit the syringe, a dose is larger than the vial, or the amount is under 1 unit
- Step-by-step illustrated guide: how to mix your peptide
- Guide for moving mixed peptide into a sterile 3 mL pen cartridge
- A “Choosing a pen” section with Aaron’s Research Pen V4 and V4 Plastique recommendations, including a simple comparison
- A plain-English guide to using a 0.22 micron syringe filter (optional but recommended) when moving mixed peptide into a pen cartridge, plus Aaron’s Amazon picks for transfer supplies
- A storage tip to keep mixed peptides in the fridge and out of light
- A “Label your vial or pen” section with a clearly marked example label, plus a live printed-style “Your label” preview that fills from the peptide and vial drop-downs (and from numbers you type yourself), an optional peptide name field so the label does not have to say “Peptide,” an optional dose-conversion line, an Edit label panel, and Copy label text
- “What you need” checklists for mixing and for cartridge transfer, with links into a “Where to buy” section
- Example U.S. purchase links for syringe sizes and common supplies (suggestions, not endorsements)
- A reassuring FAQ for common first-time worries
- Light and dark mode
- Last inputs and checklist ticks saved in `localStorage`
- A clearly visible **Start over** button at the top of the calculator that clears the numbers, drop-downs, results, and label so you can begin again (for example, after typing your own amounts and then wanting to use the drop-downs)
- A **Beginner / Advanced** switch at the top of the calculator. Beginner is the full step-by-step page. Advanced shows just the inputs, the big answer, the details, and the label, with the “How much BAC water?” table tucked into a collapsed row. Your choice is remembered, and Start over does not change it
- Installable as an app (PWA), with a Home Screen icon and offline use after the first visit
- No build step and no external dependencies — just open the file, or visit the live site to install it

## How to use

1. Open `index.html` in any modern browser, or visit the GitHub Pages URL above after enabling Pages on this repo (Settings → Pages → Deploy from branch → `/` on `main`).
2. Choose **I’ll use a syringe** or **I’ll use a pen**.
3. Enter the milligrams on the vial label, how many milliliters of water you are adding, and your desired dose (the amount you want in each shot).
4. Read the big answer. For a syringe, draw to that numbered line. For a pen, dial that many units.
5. If you want to throw out what you entered and start from the drop-downs (or from a blank form), tap **Start over**.

There is also a “Show me an example” link that fills in **10 mg + 2 mL of water, 250 mcg dose**. That example is only there so you can see the math. It is not a dose for you.

You can optionally pick a peptide and a common vial size first. That only fills the milligram box in step 1. There is also an optional **Peptide name** box for the name on your label, which is useful when you type the numbers yourself.

## How to install this app

The live site can be installed on your phone or computer, so it opens like an app and can still be used if you are offline (after you have opened it once).

**On Android, or in Chrome or Edge on a computer:** open [the live site](https://asb81689.github.io/peptide-calculator/). If a button that says **Install this app** appears, tap it and confirm. You can also use the browser menu and choose **Install app** or **Add to Home screen**.

**On an iPhone or iPad:** open the site in Safari (not in a shortcut inside another app). Tap the **Share** button, then tap **Add to Home Screen**.

The install files are `manifest.webmanifest`, `sw.js`, and the PNGs in `icons/`. To regenerate the icons, run `python3 icons/generate-icons.py` from the project folder. Installing and offline use need the site to be served over https (or localhost). Opening the raw `index.html` file from disk will not register the service worker.

## Adding a peptide

The optional drop-downs are built from one JavaScript object in `index.html`, near the top of the script: `PEPTIDE_CATEGORIES` and `PEPTIDES`. To add a peptide, append an object like this:

```js
{ id: "bpc-157", name: "BPC-157", category: "healing", sizes: [5, 10] }
```

- `id` should be unique (lowercase, no spaces).
- `name` is what appears in the Peptide menu.
- `category` must match a `PEPTIDE_CATEGORIES` id (`healing`, `metabolic`, `gh`, `cognitive`, `bioregulator`, `immune`, `skin`, `sleep`, `sexual`, `longevity`, or `other`).
- `sizes` is an array of vial-label milligrams only — never doses or water amounts. The menu always includes “Other / type my own.”
- Optional `minMlPer100mg` is a minimum bacteriostatic water amount, in milliliters, per 100 mg of peptide. Only add this when you have a known minimum; do not invent values. GHK-Cu uses `3` (3 mL per 100 mg, so a 50 mg vial has a 1.5 mL minimum). The “How much BAC water?” helper uses this to mark rows as “too little water” and to warn if the entered water is below the minimum. It is a mixing note, not a dose recommendation.

The Peptide menu is grouped by category and sorted alphabetically inside each group. After you add an entry, reload the page. No build step is required.

## How to mix your peptide

These are general steps. Follow the instructions that came with your vial, and ask a doctor or pharmacist if you are unsure. If you later move the mixed peptide into a pen cartridge, a syringe filter is used at that step — see **Using a syringe filter** on the page.

1. **Wash your hands** with soap and water, and dry them on a clean towel.
2. **Wipe the tops with alcohol.** Clean the rubber stopper on the peptide vial and on the bacteriostatic water vial. Let the alcohol dry on its own.
3. **Draw the bacteriostatic water** into a new syringe, checking the line at eye level.
4. **Let the water run slowly down the side** of the peptide vial, onto the powder. Do not blast it straight at the powder.
5. **Swirl gently. Never shake.** Roll or swirl the vial until the powder dissolves. Shaking can damage some peptides.
6. **Label the vial with the date** you mixed it. See **Label your vial or pen** on the page for an example, and use **Your label** in the calculator to copy or edit the wording (name, vial size, units per 1 mg, the fill date, and an optional dose line).
7. **Put it in the refrigerator** (the fridge, not the freezer, unless your instructions say otherwise). Keep mixed (reconstituted) peptides out of light. If you leave the mixed peptide in a vial, keep the vial in its box or another dark container. This page will not guess how long a mixed vial stays usable — follow your own instructions or ask a pharmacist.

## Moving mixed peptide into a pen cartridge

This is optional. Using a syringe for each dose is fine.

1. Wash your hands and work on a clean surface. Avoid touching needles, rubber stoppers, and open cartridge ends (sterile technique).
2. Wipe the cartridge’s rubber stopper, and the mixed vial’s stopper, with alcohol. Let them dry.
3. Using a sterile 3 mL Luer-lock syringe, draw the mixed peptide. If you will use a filter, draw a little extra.
4. Optional but recommended: twist a 0.22 micron sterile syringe filter onto the syringe, then put a needle on the other end of the filter. See **Using a syringe filter** on the page.
5. Slowly push the liquid into an empty 3 mL cartridge. Do not overfill. If you move the liquid as-is, the strength stays the same. If you add extra water, update the water amount in the calculator.
6. Get the air out by tapping gently and easing the plunger, following your cartridge and pen instructions.
7. Load the cartridge into a reusable 3 mL pen that is compatible with those cartridges. See **Choosing a pen** on the page for Aaron’s recommendations. Label the pen (see **Label your vial or pen**).
8. Attach a new pen needle and **prime** the pen (dial a small amount, often 2 units — check the manual — and press until a drop appears). Priming is not your dose.
9. Dial the units shown by the calculator. It uses a standard U-100 pen scale: **1 unit = 0.01 mL**, the same as a U-100 syringe. Keep the loaded pen in the fridge and out of light; the pen helps shield the liquid every time the fridge is opened and closed.

**Pens vary.** On some pens each click is 1 unit; on others a click is a half unit, or the scale is different. Check your pen’s manual, and do not assume clicks and units are the same.

## What you need

**For mixing:** bacteriostatic water, alcohol prep pads, insulin syringes (U-100), labels or a marker, a refrigerator, a sharps container, and gloves (optional).

**For cartridge transfer, also:** a 3 mL Luer-lock syringe and transfer needle, optional 0.22 micron syringe filters (used when the mixed peptide is in the 3 mL syringe and ready to go into the cartridge), empty 3 mL pen cartridges, a reusable 3 mL pen compatible with those cartridges, and pen needles (a common size is 4–6 mm, 31–32G).

**Optional but nice to have:** a 3 mL cartridge holder with a 4-slot storage case and purge / fill station, and a NIIMBOT D110 Bluetooth label maker.

This is a generic parts list, not a recommendation of any brand. The page’s **Where to buy** section has example product pages you can open in a new tab.

## Where to buy

The links below were live U.S. product pages on **Sunday, December 6, 2026, Pacific time**. Prices change. These are suggestions, not endorsements, and not the only places to shop. Check with a pharmacist before you buy. Some pharmacies keep syringes and needles behind the counter, and some states ask for an ID or a prescription. In California, adults 18 and older can usually buy syringes without a prescription.

The main insulin-syringe links below are **SureComfort U-100, boxes of 100**, on Amazon (sold by EXPRESSMED, shipped by Amazon). EasyTouch 31-gauge × 5/16 inch (8 mm) boxes of 100 were not in stock on Amazon at the time of this check. The 0.3 mL size is 31G × 5/16 inch (8 mm). The 0.5 mL size is 31G × 1/4 inch (6 mm), because the 8 mm 0.5 mL listing was out of stock. The 1 mL size is 30G × 5/16 inch (8 mm), because 31G 1 mL boxes were out of stock. A 30-gauge needle is a little thicker than 31-gauge. EasyTouch 31G × 5/16 inch (8 mm) boxes are still listed under other stores.

### 1 mL syringe (numbers go up to 100)

- [SureComfort 30G × 5/16" (8 mm), 1 mL, box of 100, Amazon, $18.95](https://www.amazon.com/dp/B0F75YDF17) (in stock; sold by EXPRESSMED, shipped by Amazon)
- Other stores: [EasyTouch 31G × 5/16", HealthWarehouse, $18.54](https://www.healthwarehouse.com/easytouch-insulin-syringe-31-gauge-1cc-5-16-100ct) · [Carewell, $24.02](https://www.carewell.com/product/easy-touch-u-100-insulin-syringes-short-needle-31-gauge/?sku=831165-BX100)

### 0.5 mL syringe (numbers go up to 50)

- [SureComfort 31G × 1/4" (6 mm), 0.5 mL, box of 100, Amazon, $18.99](https://www.amazon.com/dp/B0DVB6V5R7) (in stock; sold by EXPRESSMED, shipped by Amazon)
- Other stores: [EasyTouch 31G × 5/16", HealthWarehouse, $18.54](https://www.healthwarehouse.com/easytouch-insulin-syringe-31-gauge-5cc-5-16-100ct) · [Carewell, $24.02](https://www.carewell.com/product/easy-touch-u-100-insulin-syringes-short-needle-31-gauge/?sku=831565-BX100)

### 0.3 mL syringe (numbers go up to 30)

- [SureComfort 31G × 5/16" (8 mm), 0.3 mL, box of 100, Amazon, $18.99](https://www.amazon.com/dp/B004Q78XNY) (in stock; sold by EXPRESSMED, shipped by Amazon)
- Other stores: [EasyTouch 31G × 5/16", HealthWarehouse, $18.54](https://www.healthwarehouse.com/easytouch-insulin-syringe-31-gauge-3cc-5-16-100ct) · [Carewell, $24.02](https://www.carewell.com/product/easy-touch-u-100-insulin-syringes-short-needle-31-gauge/?sku=831365-BX100)

### Other supplies

**Aaron’s Amazon picks** for transferring bacteriostatic water and peptides (Sunday, December 6, 2026, Pacific time; prices change):

- Alcohol prep pads: [CURAD, 400 count, 70% isopropyl, thick 1-ply, $4.49](https://www.amazon.com/dp/B00KOSP454) (in stock). Alternative: [EasyTouch 200 count, HealthWarehouse, $8.90](https://www.healthwarehouse.com/easytouchr-alcohol-prep-pads-spun-lace-200ct)
- 3 mL Luer-lock syringes without needle: [ginallt, 50 pack, $12.99](https://www.amazon.com/dp/B0DHWSPQ4B) (in stock)
- Transfer tips: [TENKAIWICK 29G × 1/2 inch (13 mm), 150 pack, $9.99](https://www.amazon.com/dp/B0BY1CH11G) (in stock; from Aaron’s own use, these work great). The listing says industrial and laboratory use only, not for medical use. Alternative: [BD/Embecta 3 mL Luer-Lok with 23G × 1" needle, box of 100, HealthWarehouse, $42.95](https://www.healthwarehouse.com/bd-syringe-23-gauge-3cc-1-needle-100-count)
- Syringe filters: [Biomed Scientific sterile hydrophilic PES, 0.22 µm, 13 mm, 10 pack, $11.99](https://www.amazon.com/dp/B087FXPH93) (in stock; about $1.20 each)
- Pen needles: [GLUCO-CARE 32G × 5 mm, 100 count, $9.97](https://www.amazon.com/dp/B0DL4YCZBZ) (in stock; from Aaron’s own use, 5 mm tips stay hidden in the V4, and anything longer than 5 mm will show). Alternative: [EasyTouch 32G × 4 mm, box of 100, HealthWarehouse, $29.30](https://www.healthwarehouse.com/easytouch-pen-needle-32-gauge-5-32-100ct)
- Empty 3 mL pen cartridges: [ZORLIX 30 pack, $13.99](https://www.amazon.com/dp/B0GX1TKK6S) (in stock; from Aaron’s own use, these fit all his pens, including the V4 and V4 Plastique). The listing says compatible with V1 and V2 pens.
- Optional but nice to have: [3 mL cartridge holder with purge tower and 4-slot storage case, $14.99](https://www.amazon.com/dp/B0FS13HQJJ) (in stock; for 12 mm × 64 mm 3 mL cartridges)
- Optional label maker: [NIIMBOT D110 Upgrade Mini Label Maker, White, with 1 label tape, $15.99](https://www.amazon.com/dp/B0D1CBDFP3) (in stock, sold by NIIMBOT-Direct)
- Sharps container: [Alcedo 1-quart, Amazon, $6.95](https://www.amazon.com/dp/B0BFJW6X41) (in stock, sold by Alcedo Health, shipped by Amazon)
- Sharps container (pharmacy option): [BD/Embecta 1.4-quart collector, HealthWarehouse, $11.54](https://www.healthwarehouse.com/bd-embecta-305557-sharps-collector-1-4qt-red) (in stock)

**Bacteriostatic water:** See the page section *Bacteriostatic water vs. Hospira bacteriostatic water* for a plain-English comparison (Hospira/Pfizer DailyMed label, CDC 28-day opened-vial guidance).

- Aaron’s chosen listing: [Peptide Supply Co. BAC Water](https://www.peptidesupplyco.com/product/bac-water). On Sunday, December 6, 2026, Pacific time, the page showed a **10ml** size at **$10.00** per single vial (3-pack $25, 5-pack $35, 10-pack $45) that was not labeled Hospira, and a size labeled **Hospira 30ml** at **$22.00** per single vial (3-pack $58). The listing is marked research-use-only and “not for human consumption.”
- FDA-approved Hospira / Pfizer prescription option: [Henry Schein, Pfizer Injectables 30 mL, 25/package, NDC 0409-3977-03](https://www.henryschein.com/us-en/medical/p/pharmacy/rx/sterile-water-inj-bact-mdv/1047765). That page requires a prescription or state license and does not show a public price. A local pharmacist may be able to special-order a single vial.


**Reusable 3 mL pens (Aaron’s recommendation):** See the page section *Choosing a pen*. Both Peptide Critic pages were live and in stock on Sunday, December 6, 2026, Pacific time. Prices change. Both listings are marked for research use only, not for human or veterinary use.

- [Research Pen V4, $24.99 per pen](https://peptidecritic.com/store/research-peptide-pen-v4-black): standard 3 mL cartridges; 8 colors (Black, Blue, Green, Bronze, Silver, Gold, Red, Rose Gold); concealed needle tip. From Aaron’s own use, tips 5 mm and shorter stay hidden; anything longer than 5 mm will show. Aaron’s first suggestion. He notes leftover liquid can remain in the cartridge.
- [V4 Plastique Research Pen, $23.99 per pen](https://peptidecritic.com/store/v4-plastique-research-pen): one color (Black). Aaron’s next-best choice if you want the pen to dispense nearly everything out of the cartridge; you lose the hidden needle tip.

**Empty 3 mL pen cartridges:** Aaron’s pick is the [ZORLIX 30-pack, $13.99](https://www.amazon.com/dp/B0GX1TKK6S) listed above. From his own use, these fit all his pens, including the V4 and V4 Plastique. Using a syringe for each dose is also a complete option.

## Formulas

All syringes and the pen mode in this calculator use the U-100 scale, so **100 units = 1 mL**, and **1 unit = 0.01 mL**.

```
concentration (mg/mL) = peptide (mg) ÷ water (mL)
mcg per unit          = (peptide (mg) × 1000) ÷ (water (mL) × 100)
units to draw or dial = dose (mcg) ÷ mcg per unit
volume (mL)           = units ÷ 100
doses per vial        = (peptide (mg) × 1000) ÷ dose (mcg)
```

If the dose is entered in mg, it is converted first: `dose (mcg) = dose (mg) × 1000`.

**Example** (for checking the math only — not a recommended dose): 10 mg peptide + 2 mL water, 250 mcg dose

- Concentration = 5 mg/mL (5,000 mcg/mL)
- mcg per unit = 50
- Units to draw or dial = 5 (0.05 mL)
- Doses per vial = 40
- Plain-language answer: “Draw to the 5 line on your syringe.”

## Disclaimer

This calculator and these guides are for informational math and general technique only. They are not medical advice, a dosing guide, or a substitute for professional care. Peptide use can carry risks. Confirm vial labels, reconstitution instructions, and any dose with a qualified doctor or pharmacist. Do not use these results to diagnose, treat, or choose a dose.

## License

MIT License © 2026 Aaron Brown

Built with Grok Bot
