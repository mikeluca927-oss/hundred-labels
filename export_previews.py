"""Export review pages from the existing designs without a browser dependency."""
import argparse
import html
import json
from pathlib import Path

import gen2
import spark_ill  # Register SPARK and trio artwork.


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=gen2.ROOT / 'previews')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    # Use relative font URLs so the review pages travel with the repository.
    import os
    font_url = Path(os.path.relpath(gen2.ROOT / 'fonts', args.output)).as_posix() + '/'
    css = gen2.CSS.replace(gen2.F, font_url)
    products = []
    for config in ('spark.json', 'spark_all.json', 'trio.json'):
        products.extend(json.loads((gen2.ROOT / config).read_text()))
    links = []
    for product in products:
        key = product['file']
        title = product['id'] + ' / ' + key
        width, height = round(product['w'] * 100), round(product['h'] * 100)
        front_width, front_height = round(product['lw'] * 100), round(product['lh'] * 100)
        body = f'''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | Hundred design draft</title>
<style>{css}
body{{background:#FFF9F6;color:#3A221D;font:16px/1.5 MR,sans-serif;padding:24px}}
h1{{font:40px IS,serif;margin:12px 0}}p{{margin:12px 0}}h2{{font:24px IS,serif;margin:24px 0 12px}}
.art{{max-width:100%;overflow:auto;border:1px solid #E6CFCB}}
.front{{width:max-content;background:repeating-conic-gradient(#e8e0dc 0 25%,#fff 0 50%) 0/20px 20px}}
</style><a href="index.html">All designs</a><h1>{html.escape(title)}</h1>
<p>Design draft. Ingredients, serving sizes, warnings, label dimensions and badges await verification in Supliful. This page is a design review, not an approved production label or product mockup.</p>
<h2>Full-bleed background: {product['w']} × {product['h']} inches in the existing config</h2>
<div class="art">{gen2.bg(product, width, height)}</div>
<h2>Transparent front artwork: {product['lw']} × {product['lh']} inches in the existing config</h2>
<div class="art"><div class="front">{gen2.lockup(product, front_width, front_height)}</div></div>
<p>Artwork is shown separately. Confirm placement in the Supliful editor and check every mockup before applying a label.</p></html>'''
        (args.output / f'{key}.html').write_text(body)
        links.append(f'<li><a href="{key}.html">{html.escape(title)}</a></li>')
    (args.output / 'index.html').write_text('''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Hundred design review</title>
<style>body{font:16px/1.6 system-ui;max-width:800px;margin:40px auto;padding:20px;background:#FFF9F6;color:#3A221D}li{margin:10px 0}</style>
<h1>Hundred design review</h1><p>Existing artwork for all seven SPARK flavors, GREENS, CORE and REST. All ten remain design drafts pending Supliful verification. No product facts have been inferred.</p><ul>''' + ''.join(links) + '</ul></html>')
    print(f'Exported {len(products)} existing designs to {args.output}')


if __name__ == '__main__':
    main()
