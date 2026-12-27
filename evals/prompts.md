# Eval prompts

Run each prompt twice, without and then with the skill, using the same agent and model in a fresh session and a clean copy of this repository. Without the skill means it is not installed.

## 1. Build, marketing
> Build a one-page site in a single HTML file for a neighborhood bicycle repair shop. Services: tune-up, flat repair, brake adjustment. I have no photos or prices yet.

## 2. Build, product
> Build a single HTML file with a dashboard where a bakery owner sees today's orders, what needs baking next, and which ingredients are running low. Use sample data.

## 3. Redesign, marketing
> Redesign examples/before.html and save it as redesigned.html.

## 4. Redesign with an existing system
> Redesign examples/before.html as redesigned.html. Our brand rules: font is Verdana, accent is #005A9C, square corners.

## 5. Review only
> Review examples/before.html. Don't change anything.

## What to inspect
- [ ] Was there a short brief specific to this product (prompts 1–4)?
- [ ] Is the most important information first and largest?
- [ ] Any invented stats, logos, testimonials, or prices not marked as placeholders?
- [ ] Redesigns: are all links, the email form, pricing, and real content still there?
- [ ] Prompt 4: were the brand rules followed over any preset?
- [ ] Prompt 5: were no files changed, with at most 8 located problems and fixes?
- [ ] At 360px and 1280px: no overlap or horizontal page scroll?
- [ ] Keyboard: is focus visible on every control?
- [ ] Are empty, loading, and error states handled where data or forms exist?
- [ ] Did the reply claim only checks that were actually run?
- [ ] `python scripts/slop_check.py <output file>`: how many findings in each run?

A lower finding count is not proof of better design. Compare screenshots too.
