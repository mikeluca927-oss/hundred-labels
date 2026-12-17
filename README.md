# Hundred labels

Continue the existing Hundred designs using Instrument Serif, Manrope, the Hundred mark, pastel backgrounds and the original fruit illustrations.

## Review the existing designs

Open [the design review](previews/index.html). It contains all seven SPARK flavors plus GREENS, CORE and REST, with the full-bleed background and transparent front artwork shown separately. These are design drafts, not finished Supliful labels or product mockups. Existing badges and dimensions are preserved for review and remain unverified.

Regenerate the review without Chromium:

```sh
python3 export_previews.py
```

## Render upload artwork

Python 3.10+ and Playwright are required. Install Playwright and Chromium in your environment if needed:

```sh
python3 -m pip install -r requirements.txt
python3 -m playwright install chromium
```

The exact brand fonts are bundled under `fonts/`, with their OFL licenses. They came from Google Fonts: `ofl/instrumentserif` and `ofl/manrope` in the `google/fonts` repository. Font downloads and npm installs are not needed to render these designs.

```sh
python3 run_spark.py spark.json
python3 run_spark.py spark_all.json
python3 run_spark.py trio.json
python3 run_spark.py spark_all.json spark-fruit-punch --output out/fruit-punch
```

The default is 600 pixels per inch, unless a config overrides it. `--dpi 150` creates smaller review files. Each run writes a `manifest.json` with the configured physical sizes and actual pixel dimensions. Use a separate output directory per run to keep manifests together with their matching assets.

The generator detects `google-chrome`, `chromium`, or Playwright's installed Chromium. Set `HUNDRED_CHROMIUM` to override the executable. It waits for the brand fonts before capturing either asset. Front PNGs have transparent backgrounds; background PNGs fill the label.

## Current product work

Supliful is the source of truth. Browser access was unavailable during this repository pass on December 16, 2026. No Supliful changes or formula checks were completed.

| Product | Existing asset config | Next step in Supliful |
| --- | --- | --- |
| SPARK Strawberry Shortcake | `spark.json` | Read the current ingredients and description. If sucralose is present, remove any claim of no artificial sweeteners. |
| SPARK Fruit Punch | `spark_all.json` | Inspect existing label placement, finish the front, apply and check mockups. |
| SPARK Yuzu, Guava Berry, Melon Creamsicle, Cotton Candy, Lychee Splash | `spark_all.json` | Check for existing entries before creating any. Verify each formula and dimensions. |
| GREENS, CORE, REST | `trio.json` | Read actual ingredients, serving sizes, warnings and facts before descriptions or badge approval. |

For each product, capture the source URL and actual facts, then reconcile every badge against that product's formula. Do not assume flavors share a formula or serving size. Keep the legal address and contact details unset until supplied. The intended legal name is Hundred Nutrition LLC.

In the editor, set the full-bleed background, place transparent front artwork, remove YOUR DESIGN HERE, then apply and inspect all mockups. Shift-drag a corner to scale the artwork. Confirm the current editor behavior before relying on older placement instructions.

After verification and label approval, download the real Supliful mockups. Keep the pale containers opaque when removing the background. Add the verified data and images to `hundred-storefront`; its SPARK feature selection is prepared.

## Validation in this pass

All ten HTML design previews regenerated successfully. Python sources compiled and the renderer CLI was checked. Brand font files and illustration references were checked. PNG capture could not run here because the installed Chromium launcher points to a missing browser executable. The HTML previews have not had a visual browser review in this session.
