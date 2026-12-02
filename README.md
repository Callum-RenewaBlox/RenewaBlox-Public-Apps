# RenewaBlox — Public Apps

Public-facing, self-contained site tools built by RenewaBlox. Each app is a thin
Streamlit wrapper around a standalone page — a Leaflet map, or a three.js scene —
with all data embedded and no database and no secrets. Because this repo is
public, the apps deploy as **public apps** on Streamlit Community Cloud
(unlimited, free).

The apps moved here from RenewaBlox's main repository in November 2026, when
that repository went private: on Streamlit Community Cloud an app from a
private repository starts private, and a workspace may keep only one private
app. Make changes to the apps here.

## Apps

| App | Page(s) | What it shows |
| --- | --- | --- |
| `app_srv_atlas.py` | `srv_atlas.html` + `srv_atlas_clear.html` + `srv_atlas_3d_badge.html` + `srv_atlas_fleet_badge.html` + `srv_3d_sim.html` + `srv_siting_3d.html` + `srv_siting_fleet_link.html` + `srv_fleet_3d.html` | SRV Atlas — the client view of the Scrivelsby (Home Farm AD) scheme (LN9 6JB), kept deliberately minimal: the site's satellite imagery and three badges into its models (the earlier pins, labels, cable route and load bank plot are cleared at serve time, as out of date). Three pulsing BLOX badges on the yard open the 3D Dispatch Sim (`?view=3d`), the 3D Compute Kiosk (`?view=siting`, two siting schemes on one page: option A, one 4 m kiosk for the LV board, three DCX hydro racks and their cooling loop with the dry cooler on the roof; option B, the existing kiosk extended for the board and the Winchain 10 ft hydro cooling container behind it with the dry cooler on the container roof) and ASIC Deployment, the Miner Fleet (`?view=fleet`: 40, 44 or 50 miners on the same CHP surplus, in charts and in the Winchain container with every miner coloured by its overclock as the metered year replays; `#f44-3d` and the like deep-link a fleet and view, and the kiosk page links to its 3D view) full-screen — the same app serving each route, so the map page carries none of the models' weight |
| `app_srv_contractor.py` | `srv_contractor.html` | SRV Contractor Atlas — the same site surveyed for the LV connection RFQ: switchgear detail, the full 12-photo survey including switchroom interiors, the feeder route with its tie-in and containment notes, and OSM/DNO context |
| `app_srv_electrical.py` | `srv_electrical/shell.html` + `srv_electrical/sld.html` + `srv_electrical/site3d.html` + `srv_electrical/what_we_need.js` + `srv_electrical/steps_explained.js` + `srv_electrical/glossary.js` + `static/srv_electrical/site.glb` | SRV Electrical — an AD site's LV connection drawn two ways, naming no site or address: Paktronic's quoted changeover board (LF42344) against the shared-busbar design RenewaBlox needs. Two main tabs in the brand bar, opening on **Single-line diagram** (the animated SLD: the DNO transformer, the existing 2014 board, the new board with the CHP's generator breaker, and the data-centre section with its racks, cooler and CDU), with **Site view** beside it (the same scheme on the September 2026 site model: the GRP kiosk with both boards back to back, the data-centre container under the cooler gantry, and the cable routes carrying the power, with a status pill on each asset). Each has the same two sub-tabs, **What was designed** (the quote as drawn: two 1250 A ACBs, mechanically interlocked, so the engine feeds the site or the data centre, never both) and **What we need** (the interlock removed, the miners turned down in software, and a hardwired trip that drops the racks if the engine stops), each stepping through three operating states, power drawn in engine orange or grid blue; the design and state picked in one view carry over when the other is opened. On What we need only, both views carry **What we need, step by step**, the change list for LF42344 (eleven numbered steps, each with its owner, what stays as quoted, and what we confirm before ordering), collapsed at first behind a **Step-by-step (11)** call to action: on the SLD a card under the diagram, opening to two columns on wide screens (a button under the summary opens it and scrolls there), and on the site view a card pinned top right from 1280 px, with the scene slid to the middle of the gap between the two cards (the asset labels still clear both), or below that a bottom sheet, beside the panel from 900 px (Escape or its close button shuts it). Each step opens up: on the SLD the diagram card turns into that step, its parts lit in highlighter yellow and the rest faded, with what it adds drawn in (the meters, the marshalling section, the removed interlock, a kiosk plan, the fault) and numbered markers that match **What's needed**, with **Why** and **Done when** beside the diagram on wide screens and under it otherwise, and Previous, Next and a 1 to 11 stepper to go through them; on the site view the drawer shows the same text while the camera flies to that part of the site, the equipment and cables involved are outlined, and numbered pins mark each point (with the incomer CTs, the kiosk plan's door swings and ACB draw-out space, and the fault drawn in). The step open in one view is open in the other. A **Glossary** of the key terms and acronyms sits under both views, on both tabs (a card on the SLD, the drawer on the site view, each with a filter). The site view, its three.js and its 3 MB model load only when it is first opened, so the page opens light on the SLD; `?view=site`, `?design=what-we-need`, `?state=1` to `3` and `?step=1` to `11` deep-link |
| `app_bryn_atlas.py` | `bryn_atlas.html` + `bryn_atlas_3d_badge.html` + `bryn_3d_sim.html` + `bryn_compute_3d.html` | Bryn Atlas — the client view of the Bryn Power AD plant scheme (Gelliargwellt Farm, Gelligaer CF82 8FY): where a BLOX data centre would stand, on the yard a few metres from the LV room at the CHP engines, to take about 200 kW of the site's surplus power by a short connection with no cable route across the site, kept deliberately minimal. A pulsing BLOX badge on the proposed plot opens the 3D Site Model full-screen (`?view=3d`): a three.js model of the plant, built in Blender from aerial imagery, with the data centre in place, in four tabs in the header. It opens on **Site**, the model alone. **Dispatch** plays the site's power half hour by half hour on a representative day per season (weekday or weekend, average or sunny; site load 125 kW on weekdays and 25 kW less at weekends and on bank holidays), Today against With BLOX: a live readout, the dispatch desk (two chart lanes: potential generation, and export against the 1.8 MW limit), Bryn's extra export as a single assumption (350,400 kWh a year at 16p/kWh, £56,064 a year, the figure Finance uses), and the seasons side by side in a fold that opens on demand; the data centre is 24 miners, 172.8 kW of compute installed, drawing at most 200 kW overclocked with its pumps, dry cooler and controls (their own load, about 5–8 kW, comes out of the 200 kW); with BLOX load following, export is held at 1,715 kW (85 kW headroom) against 1,675 kW today and the data centre takes the rest up to its 200 kW, and that target and the engines' warm-weather easing are set so a typical year matches the Finance tab (350,400 kWh of extra export, and 1,548,857 kWh into the data centre in a typical year: less 5% for outages, the 84% site capacity factor the revenue-share model uses); the scene follows the clock (the sun, the data centre rising out of its slab, its fans and the solar roofs' glow). **Finance** is the walk-through of the three ways of funding it (RenewaBlox funds it, 50:50 CAPEX share, Bryn funds it), from the revenue-share model for the final deployment (*Bryn Recycling 172.8kW final*, 19 October 2026: 172.8 kW, 24 miners, RenewaBlox's option recovering its CAPEX over 24 months; the options are scaled to the model's site-level outputs, £593,693 over the contract and a 17.6-month project payback) with Bryn's extra export added to Bryn's side: the panel is led by the 50:50 CAPEX share, opening on it in every size and keeping a soft amber mark on it when another option is chosen, and starts as a pill quoting it (Bryn receives £577,166), with the engine strip along the bottom; the strip maximises into a big-figure view led by the installation's 5-year total contract value; the pill opens a card of the three options, the chosen one showing what Bryn receives, its payback and a sparkline (and from then the split callout rides on the unit), and "Cash flow, year by year" widens it for the discussion: the options as chips with each one's outlay, total and payback, the answer in one line ("Bryn receives £755,274 over 5 years · paid back in 14.4 months"), one sentence on how the option works, what Bryn puts in against what it receives as two bars, and each side's cash in hand year by year on one fixed scale, with the installation and every model figure behind one disclosure; the engine strip stays under the wide panel when both fit. **Export only – assumes no Bitcoin** is the hypothetical with no Bitcoin income: Bryn's £280,320 over 5 years from its extra export alone against what it puts in under each option (paid back in 19.6 months on the 50:50 CAPEX share, 39.2 months when it pays it all), anchored on the 50:50 CAPEX share, which the tab opens on and keeps softly marked, with the sum behind it along the bottom and Bryn's £91,684 half paid back in 19.6 months on a 5-year line; the two tabs share the chosen option. Opened as a plain file, `bryn_3d_sim.html?tab=dispatch`, `?tab=finance` or `?tab=export` starts on that tab and `?deal=card`, `?deal=open` and `?engine=max` start Finance at those stages (the Streamlit frame passes no query string through, so the app always opens on Site). A second, teal badge on the compute container's spot by the LV cabinet opens the Compute Render full-screen (`?view=compute`): the yard south of the feed tank rebuilt in metres from imagery and the 13 October 2026 site photos, with the Green Hash 10 ft container in place and the two ways of placing its dry cooler (on the roof, or on the pad beside it), the LV cabinet at the west end of its compound by the Heras line with the transformer a walkway east of it, the cable route into the open trench, and every part carrying its source and what was assumed (click it); the same app serves each route, so the map page carries none of the models' weight |
| `app_kld_atlas.py` | `kld_atlas.html` + `kld_hydro_chrome.html` + `kld_interactive.html` | KLD Atlas — Kinlochdamph 999 kW run-of-river hydro (Loch Damh, Wester Ross): site assets, the 11/33/132 kV network and the two SSEN connection options. A pulsing BLOX badge on the powerhouse opens the 3D Revenue Sim full-screen — the same app serving `?view=3d`, so the atlas page carries none of the model's weight |
| `app_ihn_atlas.py` | `ihn_atlas.html` + `ihn_heat_chrome.html` + `heat_network_3d.html` | IHN Atlas — the IHN heat network: a still, daytime three.js satellite atlas of the district with the network main, the existing and proposed connections, the 11 kV route and the HNES blocks drawn on the imagery, and the 76 × 25 m plant room cut away under the block; four camera views (Overview, the Plant room as an amber call to action, EC1, EC2) with a caption that follows the view, a key, layers and a Council site-map overlay. A pulsing BLOX badge over the plant room opens the dispatch model, Heat Network 3D, full-screen — the same app serving `?view=3d` with the same model file the investor pack serves, all data included, so the atlas page carries none of the model's weight |
| `app_kh_atlas.py` | `kh_atlas.html` | Keith & Huntly Atlas — the decision page for the two Moray primaries SSEN has priced: a three.js satellite scene of each substation with SSEN's proposed works (joints, cable, metered RMU, the 33 kV diversion at Huntly) and Savills' siting options drawn on it, and a nine-step, keyboard-driven telling of the two budget estimates built for presenting to the team. It opens and closes on a **cost ladder** (find out / secure a place / connect / our own works) under a Both £2,170 · Huntly £1,240 · Keith £930 · Neither £0 switch (the minimum SSEN fees for feasibility studies), walks Keith's £150,000 for 1,999 kVA (1,300 kVA applied for) and Huntly's £110,000–£121,000 for 2.78 MVA over the scene with what each figure covers and what Savills inferred is left in the breakers, says plainly that the two figures are **not like for like** (Keith's has SSEN digging; Huntly's leaves the digging, civils, transformer and LV side to RenewaBlox and carries a 150 m diversion), names the gates before anything can be lodged (a landowner's Letter of Authority, and Savills' fees from its October 2025 proposal: £1,200 per DNO pre-application meeting, £7,500 to submit a connection application, land procurement TBC), and ends on three decision lines. Arrow keys step, `1`–`9` jump, `D` opens the site's detail drawer (scope, exclusions, the full capacity chart, the ranked plots, every open question), `S` the sources, `L` the camera and layer popover, `?` the key map; `?beat=n` or `?step=decide` deep-links a step, `?still` skips the flights. Unknowns stay unknown on the page: RenewaBlox's own works are "to be costed", never a number |
| `app_moray_atlas.py` | `moray_atlas.html` | Moray Cluster Atlas — the Keith & Huntly primaries (the only two green-headroom primaries in the Savills Moray screen): candidate plots, ownership areas, GSP saturation, the 33/132/275/400 kV network and the offshore wind landing on it |
| `app_srv_3d_sim.py` | `srv_3d_sim.html` | SRV 3D Sim — the Scrivelsby Peaker: a three.js model of the Home Farm AD site with a half-hourly dispatch simulation of the 350 kW switchable block over a real metered year, and the site survey photography on every asset pin |
| `app_investor_demo.py` | `investor_demo_home.html` + `peaker_plant_3d.html` + `kld_interactive.html` + `heat_network_3d.html` + `demand_for_constraints_3d.html` | Investor Demo — a landing page for prospective investors that packs the interactive 3D models: Peaker Plant 3D (the peaker business model as a living site, `?view=peaker`), Hydro 3D (the KLD powerhouse and its in-room data centre, `?view=hydro`), Heat Network 3D (the IHN heat network and the data centre that heats it, a year half-hour by half-hour, `?view=heat`) and Demand for Constraints 3D (the Moray cluster north of the B4 constraint and the two BLOX halls NESO dispatches to absorb curtailed wind, `?view=dfc`). **Investor data is gated:** on Hydro 3D, Heat Network 3D and Demand for Constraints 3D the panels that carry the figures are blurred and inert at serve time and a card points to the investor portal (`GATED` in the entry file — the model files are untouched, and the portal edition serves them unblurred) |
| `app_investor_portal.py` | `investor_portal_home.html` + the same four model files | Investor Portal — the Investor Demo duplicated at the URL the investor portal links to, so the portal keeps the full pack while the public demo is cut back; when `PORTAL_PASSCODE` is set in the app's Streamlit secrets (never in the repo) every view is locked: the portal's button carries the key in its link (`?k=<key>`, printed by `portal_key.py`) so investors clicking through from the logged-in portal never see a prompt, and a code prompt is the fallback for anyone sent the code by other means; whichever way in, the pack's own links carry the key on, so the model links never re-ask, and a cookie lets a later return to the bare URL skip the prompt too. The files themselves stay public in this repository whatever the gate says |
| `app_investor_demo_aus.py` | `investor_demo_aus_home.html` + `peaker_plant_3d.html` + `kld_interactive.html` + `nem_negative_price_atlas.html` | Investor Demo (Australia) — Peaker Plant 3D and Hydro 3D plus NEM 3D (mining economics across the Australian NEM, `?view=nem`), on its own URL for the investor group that model was built for |
| `app_peaker_3d.py` | `peaker_plant_3d.html` | Peaker Plant 3D standalone — the same peaker model on its own link, for client brochures (AD operators): no landing page, no pack navigation, straight into the model, prices in **p/kWh** |
| `app_peaker_demo.py` | `peaker_plant_3d.html` | Peaker Demo — the pack's Peaker Plant 3D on a link of its own, for sending the peaker without the rest of the pack: no landing page, no pack navigation, prices in **£/MWh**, and tailored for an energy-literate audience (strike opens at £80 on a £50–£100 range; the export price is named **DA + gDUoS**) |
| `app_generator_demo.py` | `generator_demo_home.html` + `peaker_plant_3d.html` + `kld_interactive.html` | Generator Demo — the client pack for generators RenewaBlox is reaching out to, with tem, on its own URL: a landing page that puts the two partners together (through tem and P442, a better PPA for renewables of all types; through RenewaBlox, any excess monetised by compute at the point of generation, drawn as an illustrative week of output split at the export limit), with a PPA check beside the headline (export MPAN and PPA end date, or a PPA statement), then sorts the models by the client's sector, each sector led by the same two steps (a better PPA through tem, then RenewaBlox), with the peaker under **Fuelled Renewables** as the **Peaker Plant model** (`?view=peaker`, prices in **p/kWh**) and the hydro under **Stranded Renewables** as the **Run-of-River Hydro model** (`?view=hydro`). Each model's header carries its client-pack name, the pack bar names the sector and offers a "Talk to us" email link, and nothing is gated — the investor-portal blur is for investors |
| `app_business_demo.py` | `business_demo_home.html` + `business_site_analysis.html` + `business_haas.html` + `heat_network_3d.html` | Business Electricity — RenewaBlox with tem, the client pack for businesses that buy electricity: a landing page that explains what's in a business bill and who works on which side of the meter (the animated BLOX wordmark marks RenewaBlox's side), sets out tem's supply (RED, priced against tem's UK renewable portfolio through its Rosso platform) and the RED Plus benefit (P442 exempt supply) as the foundation of every tier, then offers three tiers, each including RED and RED Plus and building on the one before: **Tier 1, Holistic Site Analysis** (`?view=site`, an interactive example report on an illustrative site built from tem's example quote — capacity, night-rate timing, power factor, levies and bands, with a running total), **Tier 2, Heat-as-a-Service** (`?view=haas`, an animated isometric site heated by Bitcoin miners through a large dry cooler or as space heaters) and **Tier 3, Heat Network** (`?view=heat`, Heat Network 3D, served with all of its data) |
| `app_electricity_portrait.py` | `electricity_portrait.html` | Electricity Portrait — an anonymised church charity's electricity: fourteen months of half-hourly meter readings told in plain English, in three tabs (Charity consumption, a donut of business against charity use with the ~79% charity share set against the 60% line for the charity rate of VAT; Electricity portrait, the findings in full; June 2027 simulation, renewal against moving to tem). The page names no client, address or meter number; the data and the charity analysis are unchanged |
| `outreach/app_outreach.py` | none — native Streamlit (`outreach/sections.py`, `outreach/toolkit.py`, `outreach/ui.py`) | Outreach Strategy — RenewaBlox × tem's business outreach strategy (working draft of 2 October 2026) as an app: seven pages under a sticky tab rail, each on its own address (`/`, `/offer`, `/linkedin`, `/strategies`, `/plan`, `/compliance`, `/toolkit`). Overview (the Bill X-ray hook, the five-channel map, the four plays, the first week's moves); Offer & targets (the edge, the claims and whose they are, the three limits, the segments and a **segment playbook** that gathers each segment's buyer, hook, LinkedIn angle, Demand Atlas source and opener on one card); LinkedIn (foundations to paid, with the funnel as a **live model**: its planning rates are sliders, and the paid stop rule follows them); Three strategies (Demand Atlas, Local Power with a generator **sizing calculator**, Borrowed trust); The plan (the 14 weeks on a chart with a **today line and live status** from the viewer's date, `?date=YYYY-MM-DD` to preview another day, and the tasks **filtered by owner**); Compliance (the two decisions, the checklist, the sources and how each was checked); Toolkit (every template and crew prompt, with the common fields **filled once** for all of them, length checks against the strategy's limits, search and a copy button on each) |
| `eunice/app_eunice.py` | none — native Streamlit (`eunice/config.py`, `db.py`, `octopus.py`, `region_lookup.py`, `scenarios.py`, `staged_flags.py`, `data_source.py`) reading `eunice/data_lite.sqlite` | Eunice — the **E**nergy **U**tilisation, **N**etwork **I**nsight & **C**omparison **E**ngine (eunice.streamlit.app): a 7-day half-hourly UK electricity price forecast by GSP region, domestic and commercial tariffs, with day 1 the live published Octopus rates and days 2–7 the model's predictions with P05–P90 bands, the likely spike and trough slots, a backtest and a solar + battery savings calculator. Moved here from RenewaBlox/Eunice-Platform, which stays the home of the model, the training and the twice-daily refresh; see *Eunice* below |

The two investor demos are separate apps on purpose: NEM 3D was built for one
group of Australian investors, so it appears only in the pack they are sent to.
The Australia pack carries Peaker, Hydro and NEM 3D; Heat Network 3D and
Demand for Constraints 3D joined the main pack first and are not in the Australia pack yet. They share this repo, the model copies and the landing-page
design; each has its own entry file and its own landing fragment. A stale
`?view=nem` link against the main pack falls back to its landing page rather
than erroring.

Five surfaces serve the same `peaker_plant_3d.html`, and they differ only in
framing — audience decides which link goes out:

| Surface | Chrome | Prices | Strike | Export price reads |
| --- | --- | --- | --- | --- |
| the two packs, `?view=peaker` | landing page + pack bar | £/MWh | £100, £40–£160 | "Price of electricity" |
| `app_peaker_demo.py` | none | £/MWh | £80, £50–£100 | "Export · DA + gDUoS" |
| `app_peaker_3d.py` | none | p/kWh (AD operators) | £100, £40–£160 | "Price of electricity" |
| `app_generator_demo.py`, `?view=peaker` | landing page + pack bar | p/kWh (generators) | £100, £40–£160 | "Price of electricity" |

Standing the peaker up on its own did not take it out of the packs: both still
carry their Peaker card, so `?view=peaker` links already sent out keep working.

Those per-surface differences are declared by the serving app and applied by the
model at load — `window.PEAKER_UNITS` for p/kWh, `window.PEAKER_CFG` for the
strike range and the export-price labels — so the HTML never forks. Both
default to the packs' behaviour when a surface declares neither. Tailor a
surface by editing its entry file, never by editing `peaker_plant_3d.html`.

The outreach strategy is the exception to the wrapped-page pattern: it is
native Streamlit (custom HTML blocks through `st.html`, with Streamlit widgets
for the parts the reader drives), so its funnel, sizing and plan status can
respond. It lives in `outreach/` because its theme does: Streamlit reads a
`.streamlit/config.toml` beside the entry script after the project one, so
`outreach/.streamlit/config.toml` (petrol and tem palette, Inter and IBM Plex
Mono, light and dark variants that follow the viewer's system) styles that
app alone and leaves every app at the root on Streamlit's default theme. Its
`outreach/requirements.txt` asks for Streamlit 1.65 or later. Two things to
know before editing it: `st.html` strips inline `<svg>` (the diagrams are HTML
and CSS), and its sanitiser drops a whole `<style>` block that contains a
`<` anywhere, so any SVG data URI in the stylesheet must be URL-encoded.

Each app reads its HTML inline and renders it with `st.iframe`, so a redeploy
always serves the current map. The one exception is the investor demos' landing
pages: HTML fragments rendered in the parent page with `st.markdown`, because
Streamlit sandboxes component iframes without `allow-top-navigation`, so links
inside one can never drive the app's `?view=` navigation.

## Generated files

`kld_atlas.html`, `moray_atlas.html`, `srv_3d_sim.html`, `srv_siting_3d.html`,
`srv_atlas_3d_badge.html`, `bryn_atlas.html`, `bryn_atlas_3d_badge.html`, `bryn_3d_sim.html`, `bryn_compute_3d.html`, `heat_network_3d.html`, `demand_for_constraints_3d.html` and `ihn_atlas.html` are built, not hand-edited. Each builder re-skins its
hand-authored source in the shared RenewaBlox design system (petrol brand
tokens, Inter, brand bar — and glass panels where the build re-skins the panels) and re-uses the source's data and
vendored payloads byte-for-byte:

| Output | Builder |
| --- | --- |
| `kld_atlas.html` + `kld_hydro_chrome.html` | `Contracts/Kinlochdamph/Atlas/build_kld_atlas.py` |
| `moray_atlas.html` | `Contracts/Savills Earth/Atlas/build_moray_atlas.py` |
| `kh_atlas.html` | `Contracts/Savills Earth/Atlas/build_kh_atlas.py` — from the working page `Keith_Huntly_Atlas.html` beside it: the three.js bundle, the scene engine, the GLB kit, the geometry, the imagery, the roundel, the wordmark and the embedded Inter face pass through byte-for-byte (cut out by exact marker; the build fails if a marker is missing or ambiguous), and the stylesheet, markup and panel code are re-authored in `parts/kh_style.css`, `parts/kh_body.html` and `parts/kh_ui.js` as the guided, decision-first page. The hand-written part is wrapped in a closure of its own inside the bundle's, because the bundle's minified names (`hl`, `li`, `mk`, …) share the outer scope and would overwrite same-named declarations. The two sites' scene geometry (`scene:` and `options:` in `SITES`) is copied verbatim from the working page so the map and the model agree; every other figure on the page is traceable to the SSEN letters, the Savills grid-surgery report and the Savills engagement letters |
| `srv_3d_sim.html` | `Contracts/Scrivelsby Farm Ltd/Atlas/build_srv_3d_sim.py` |
| `srv_siting_3d.html` | `Contracts/Scrivelsby Farm Ltd/Atlas/siting/build_siting.py` (three.js viewer bundled with esbuild; the schemes live in `siting/src/scheme.js` (option A) and `siting/src/scheme_b.js` (option B)) |
| `srv_atlas_3d_badge.html` | `Contracts/Scrivelsby Farm Ltd/Atlas/build_srv_atlas_badge.py` |
| `bryn_atlas.html` + `bryn_atlas_3d_badge.html` | `Contracts/Bryn/Atlas/atlas/build_bryn_atlas.py` — from the site layout in `bryn_site.py`, the one source the 3D model is also built from, so the plot and the features agree between the map and the model |
| `bryn_3d_sim.html` | `Contracts/Bryn/Atlas/viewer/build.mjs` (three.js viewer bundled with esbuild; both are loaded from `tools/node_modules`, so the folder can live anywhere). The scene is generated in Blender by `blender/build_scene.py` from `bryn_site.py` and compressed by `tools/optimize_glb.mjs`; the commercial figures live in `viewer/src/data.js`, transcribed from the revenue-share model for the final 172.8 kW deployment (24 miners); `viewer/src/finance.js` adds Bryn's extra export and works out the paybacks with it and the Export only figures, and `viewer/src/ui.js` lists the few values it derives for display; the Dispatch tab's model is `viewer/src/model.js` (from the 14 October 2026 seasons handover, set to match the Finance tab's energy and extra export), its desk chart `viewer/src/chart.js` and its panel `viewer/src/dispatch.js` |
| `bryn_compute_3d.html` | `Contracts/Bryn/Atlas/atlas/build_bryn_compute.py` — from the compute siting render `blender/bryn_site.html` (a self-contained three.js page generated outside the folder, in Blender via bpy): the builder keeps its scene and bundle, moves the parts the October 2026 layout changed by patching the embedded GLB and metadata (the LV cabinet, the transformer, the trench, the ground cooler), re-skins the page in the design system from `bryn_compute.template.html` and appends its own edition of the render's app code, `bryn_compute_app.js`, which draws the pipes and the cable route from the metadata |
| `heat_network_3d.html` | `Contracts/<IHN client>/Atlas/build_heat_network_3d.py` — from the client edition of the IHN heat-network model, with the site anonymised to IHN: the brand bar, house type and chips go on, the Google Fonts links come off, and the scene, panels, data and payloads pass through byte-for-byte |
| `ihn_atlas.html` | `Contracts/<IHN client>/Atlas/build_ihn_atlas.py` — from the in-house IHN Atlas 3D scene (`IHN_Atlas_3D_1.html`): the house bar, light glass panels and white callouts go on, the live-dispatch inset, the dispatch desk, the settlement clock and the sky switcher come off (the dispatch series with them, so the page is lighter than its source), the sky is fixed at day, and the scene, its data, the imagery and the vendored three.js pass through byte-for-byte. The scene script is minified, so every cut is an exact-string splice that must match once or the build fails; the build also fails if the source's link to the investor portal, or its access key, survives |
| `demand_for_constraints_3d.html` | `Data Room/Inhouse IP/Atlas 3D/DfC/build_dfc_3d.py` — from edition 4 of the in-house DfC model (`make_edition_4.py` derives it from edition 3: Heat Network pacing, a full-year opening run with three highlight days, state-keyed weather, and the wholesale projection's continental coupling with a consistent price stack and RO roll-off, all editable in the assumptions drawer): the brand bar, house type and chips go on, the footer row comes off, the layout is tidied for a laptop screen, and the scene, model, data and payloads pass through byte-for-byte |

`srv_atlas_3d_badge.html` is the 3D-sim gateway for the client atlas: the BLOX
badge, the popup call-to-action rows and the overlay. `app_srv_atlas.py`
appends it to `srv_atlas.html` at serve time, so the hand-maintained map file
stays pristine and the sim loads through `?view=3d` only when opened.

The SRV Miner Fleet (`?view=fleet`) has no builder yet. `srv_fleet_3d.html` is
the dashboard model's page ("Scrivelsby 40 vs 44 vs 50 miners"), edited in place:
its data is inlined as `window.FLEET_DATA` and three.js r128 with OrbitControls is
inlined as globals (the other SRV pages bundle their own three.js privately: r169 in the 3D sim, r185 in the kiosk page). If the numbers
change, regenerate `FLEET_DATA` from the dashboard model and re-inline it. Each fleet's
racks are in `RACKS` in the page's script: 40 miners in two standard racks of 20, 44 in two
taller custom racks of 22, 50 in three racks (17, 17 and 16), drawn in the 3D view and named
in the 2D lead and cost card. No modelled figure depends on them (the dashboard's rack cap
never binds, and break-even and payback price the extra miners only, as the cost card says). Its ways
in are two hand-maintained layers that `LAYERS` in `app_srv_atlas.py` appends at
serve time, so a rebuild of the generated pages cannot drop them:
`srv_atlas_fleet_badge.html` (the third badge, **ASIC Deployment**, paired under the
3D Compute Kiosk badge; it reuses `srv_atlas_3d_badge.html`'s styles, so it is
appended after it, and on a narrow map it pans the view sideways until all three
badges fit) and `srv_siting_fleet_link.html` (a call to action under the option text
on the kiosk page, opening the fleet's 3D view).

The map itself is cleared at serve time too. `srv_atlas.html` (generated by
`build_srv_client_atlas.py`) still draws the earlier scheme: the numbered asset pins,
outlines and labels, the proposed cable route with its labels, the proposed compute
load bank plot and the layer switch for them. All of that is out of date, so
`srv_atlas_clear.html`, appended first, takes every overlay off the map before the
badges go on, leaving the satellite imagery and the three badges. When the builder is
next updated, drop the old drawing there and this layer can go. Inside the app the fleet page
reads and writes the app page's hash, so `?view=fleet#f50-2d` deep-links.
`bryn_atlas_3d_badge.html` does the same job for `app_bryn_atlas.py`, with two
badges: the BLOX logo on the proposed plot, which opens the 3D Site Model, and
a teal fan chip on the compute container's spot by the LV cabinet, 20 m west of
the plot, which opens the Compute Render (`?view=compute`); the data-centre and CHP
popups carry a CTA row for each.

The investor demos' model pages are copies of their upstream sources — refresh
them after an upstream rebuild:

| Copy in this repo | Used by | Source of truth |
| --- | --- | --- |
| `peaker_plant_3d.html` | both packs + generator pack + `app_peaker_3d.py` + `app_peaker_demo.py` | internal Atlas 3D build (`peaker_plant_3d_2.html`) |
| `kld_interactive.html` | both packs + generator pack + KLD Atlas | `Contracts/Kinlochdamph/Atlas/kld_live_3.html` |
| `nem_negative_price_atlas.html` | Australia pack | internal Atlas 3D build (`nem_negative_price_atlas_2.html`) |

Both packs and the standalone peaker serve their model pages with small
presentation-only CSS patches (`PATCH_CSS` in the packs, inline in
`app_peaker_3d.py`) — the peaker's guided-tour view strip is hidden in all
three — so the files themselves stay byte-for-byte copies of upstream. The
generator pack goes one step further and renames each model in its own header
(`title` in `MODELS` in `app_generator_demo.py`, an exact-string swap of the
`<h1>`): if an upstream rebuild changes that heading the swap simply misses and
the model keeps its own title, so check the pack after refreshing a copy.
`app_kld_atlas.py` does the same for `kld_interactive.html`, appending
`kld_hydro_chrome.html` (design-system overrides plus the "Atlas" control back
to the map). **Never edit `kld_interactive.html` to add atlas-specific chrome** —
it is served by four apps, and a "back to the KLD Atlas" button baked into it
would appear, pointing at the wrong place, in both investor packs and the
generator pack.

## SRV Electrical sources

`app_srv_electrical.py` has no builder: its sources live in `srv_electrical/`
and are edited in place, and the app assembles them at serve time, filling the
shell's placeholders with the two pages (as inert JSON in `<script>` blocks,
`<`, `>` and `&` escaped), about 120 kB in all. Each page runs in its own frame
under the shell's brand bar, built the first time its tab is opened. The site
model is not in the page: the site view fetches it from
`app/static/srv_electrical/site.glb` when it is first opened, which Streamlit
serves from `static/` beside the entry script because `.streamlit/config.toml`
turns on `enableStaticServing` (repo-wide: every app at the root shares
`static/`, so each also serves the model, which is public in this repo anyway). While the SLD is open the site view's render loop idles,
and the camera is framed from the size the view is first shown at. The pages
report the reader's own picks to the shell (`postMessage` of `{lv: {tab, idx, step}}`)
and expose `window.LV.show(tab, idx, step)`, with `tab` `'lee'` or `'ours'`, `idx`
the operating state and `step` the open step of What we need (or `null`), both
counted from 0, which is how the other view opens on the same design, state and
step.

| File | What it is | Where things live |
| --- | --- | --- |
| `shell.html` | the brand bar with the two main tabs, and a pane per view | the views in `VIEWS`; the deep links arrive as `window.__LV_QUERY`, `{view: 'site', design: 'ours', state: 0 to 2, step: 0 to 10}` (the app checks the query string and counts `?state=` and `?step=` down from 1) |
| `sld.html` | the single-line diagram, a page of its own: opened outside the app it works without the step list and glossary, which the app fills in | the operating states and copy in `TABS`; the geometry in `SEG` (wires), `BUS` (busbars) and `BRK` (breakers), every part named by a `data-k` so a step can light it; the step list's card is `#wn`, the glossary's `#gl`; a step's diagram is `MARKS` (where each mark lights and puts its number), `EXTRA` (what a mark or step draws in) and `SV` (each step's state and signals) |
| `what_we_need.js` | the step list on both views' What we need tab, `WHAT_WE_NEED`, from the handover note on RenewaBlox's revised plan for the Paktronic board (27 October 2026), verbatim except step 2 and the line on what stays as quoted, revised in November 2026 for three 250 A rack feeders in place of the quote's two 400 A | one copy: the app inlines it in place of each page's `/*__WHAT_WE_NEED__*/` data script, and refuses to serve it if it holds `</script` or `<!--`. Its comments ship with the pages, so they name nothing that must stay off them. Edit the wording only from a new handover, and never add back the item taken out of scope |
| `steps_explained.js` | each step opened up, `STEPS_EXPLAINED`: what's needed as numbered points, why, and done when; each point names the places it applies to (its marks), and `STEP_MARKS` gives each place its short name | same order as the steps; inlined into both pages with the step list. A new mark needs a place in both pages' `MARKS` |
| `glossary.js` | the glossary on both views, `GLOSSARY`: the key terms and acronyms, in alphabetical order | inlined into both pages with the step list |
| `site3d.html` | the site view, three.js 0.169.0 from jsDelivr through an import map (GLTFLoader, OrbitControls, RoomEnvironment) | the states and copy in `TABS`, the cable routes in `ROUTES`, the trip line in `TRIP_ROUTE`, the scene labels in `LABELS`, and the new kiosk, boards and data-centre container in `buildNewWorks()`; the drawer (step list, one step, or the glossary) is `#wn`, and the scene framing around it `frameView()` (the offset only: zooming out crowds the labels, which keep their size); a step's scene is `MARKS` (where each mark is pinned and what it outlines; the board positions are indicative), `CAMS` and `SV` (where the camera goes, the state, what it draws in; below 1280 px `flyToStep()` pulls that camera back or slides it until every pinned part, with its pin, clears the panel and the sheet), `HL_BOX` (the outlines round equipment) and `buildExtras()` |
| `site.glb`, in `static/srv_electrical/` at the repo root | the site model from the September 2026 siting build (Blender to GLB), fetched by `MODEL_URL` in `site3d.html` | siting options A to C, the old switch room and parts of option D are hidden at runtime by node name and group |

Site coordinates are metres, x east, y north, h up, and `P(x, y, h)` maps them
to three.js. Orange is engine power, blue is grid power, purple dashed is the
engine-status trip signal and red marks a trip (and, on the SLD's What Lee
designed, the mechanical interlock). The pages carry
the house type (Inter) and petrol accent; the operating-state colours are their
own. Known approximations: the September model is the base (the live Atlas
siting view was not reachable when the pages were built), so the Winchain
container is drawn as a plain 10 ft container under the cooler gantry; the GRP
kiosk position and the back-to-back board layout follow Paktronic's 5 × 3 m
estimate and are indicative; and the cable to the AD plant loads is schematic.

## The site-atlas pattern

`app_srv_atlas.py`, `app_kld_atlas.py`, `app_ihn_atlas.py` and `app_bryn_atlas.py`
are deliberately the same shape, so a new site can be stood up by copying any of them:

* one app, two views — the atlas by default (a Leaflet map for SRV, KLD and Bryn, a
  still three.js satellite scene for IHN), its 3D model at `?view=3d`, both
  rendered full-bleed through the same Streamlit chrome-stripping CSS (Bryn adds
  a third route, `?view=compute`, served the same way);
* the model is a route, never an in-page overlay, so the map page stays small
  (KLD is 0.31 MB) and the model gets the whole window;
* the same gateway on the map: a pulsing BLOX chip with a gradient
  call-to-action pill and a matching CTA row inside the relevant popups —
  and a map can carry more than one (SRV has two: the dispatch sim and the
  compute kiosk, each its own `?view=` route);
* the same way back: an "Atlas" pill as the first item in the model's header;
* one shared token set (`--brand:#12475e`, `--accent:#1f5f7f`, Inter, the
  `--sh-1`/`--sh-2` elevations, `--r-s`/`--r-m`/`--r-l`/`--r-pill` radii) across
  every page, defined in each build's stylesheet.

Where they genuinely differ: SRV's client build shows a top brand bar and no
side panel, KLD shows a briefing panel whose header carries the wordmark and no
top bar — giving KLD both would print the wordmark twice. SRV also stands its
CTA pill at full length because it opens over a single yard, whereas KLD opens
on 20 km of 33 kV spur and shows the short form until zoom 13.5. IHN's badge is
tracked to the plant room in the 3D scene (and docks above the caveat when the
camera is down in the plant room), and its header carries the same house bar
as the Heat Network 3D page it opens, so the two read as one product.
Bryn's badge sits on the proposed plot itself — the BLOX logo marks where the
data centre would go — and its model is in four tabs: Site (the model alone,
the first view), Dispatch (the seasons against the export limit, with the
dispatch desk), Finance (the three funding options, as a pill, then a card
of the three options, widening on demand) and Export only (the hypothetical
with no Bitcoin income), so the first view is the site and the wide views are
for the discussion. Opened as a
plain file, outside Streamlit, Bryn's model page finds the map page by
relative link (`bryn_atlas.html`); the map page's route to the model lives in
the badge layer, which only the app appends at serve time.

One consequence of Streamlit's component sandbox for all four: the frame has no
allow-top-navigation, so the gateway and the models' "Atlas" pills cannot set
the parent's location (the browser refuses it silently). Instead they create an
anchor in the parent document and click it, which the browser attributes to the
parent and so navigates the page in place; if even that is refused they rewrite
the parent's history entry and reload it, and as a last resort open the
destination in a new tab. Served outside Streamlit (a plain static host) they
navigate in place by ordinary links.

`heat_network_3d.html` is now served by four apps (the investor demo and portal,
the IHN Atlas and the business pack): **never bake atlas chrome into it** — the IHN "Atlas" pill lives in
`ihn_heat_chrome.html` and is appended at serve time, exactly as
`kld_hydro_chrome.html` is for `kld_interactive.html`.

`investor_demo_home.html`, `investor_demo_aus_home.html`,
`generator_demo_home.html` and `business_demo_home.html` are hand-authored
(wordmark and scene thumbnails inlined as data URIs) — edit them directly. Each
is a fragment (`<style>` + one `<div>`, no `<html>`/`<body>`, no scripts, every
class prefixed `rbx-`); the app strips blank lines before handing it to
`st.markdown`, and any new link in it needs an explicit `target="_self"` or
Streamlit will retarget it to a new tab. The main landing page groups its
models into delivery windows (2026/27: Peaker and Hydro; 2027 & beyond: Heat
Network plus a slot for the next model, whose delivery may run to 2029/30) with
CSS-only tabs — radio inputs and
`:checked` selectors, since scripts never run inside `st.markdown`. The first
window is the CSS default rather than a `checked` attribute: Streamlit's React
tree treats a `checked` radio as controlled and snaps it back after a click.
The Australia fragment still has the earlier single-grid design with NEM 3D as
its third card; the tabbed design has not been ported to it yet, pending a
decision on which window NEM 3D belongs to. The generator fragment is its own
design for a client audience: a dark hero with a "Which describes your site?"
picker, one feature section per sector (Fuelled Renewables, Stranded
Renewables), a three-step "How we work with generators" strip and an email
call to action. Its two scene frames are declared once each, as backgrounds on
the `.rbx-img-peaker` / `.rbx-img-hydro` classes, and shared by the picker and
the sector cards, so neither image is inlined twice.

Card thumbnails are frames taken from the models themselves, so they go stale
when a model is rebuilt. The three.js scenes render with `preserveDrawingBuffer`
and expose `window.__atlas`, so a frame is: hide the pins (`#labels`), point the
camera (`__atlas.view('hall')`), size the canvas 2:1
(`__atlas.renderer.setSize(2400, 1200, false)` with `cam.aspect = 2`), render,
then `__atlas.shoot()` for a PNG data URL. Downscale to 1200×600 and inline it
as WebP (~40 kB at quality 78 matches the other cards). Heat Network 3D has no
`__atlas` hook: its card is a plain 2:1 crop of a `#stage` screenshot taken in
Phase 2, when the thermal stores are lit. The generator page's frames are 3:2
(1320×880, WebP quality 76): the peaker from `pos [24,15,44]`, `tgt [-1,2,-8]`,
the hydro from `__atlas.view('hall')`, both with the pins off
(`__atlas.state.labels` false) and shot once the intro fly-in has settled.

The business pack's two tier pages, `business_site_analysis.html` (Tier 1) and
`business_haas.html` (Tier 2), are hand-authored full pages served in the
pack's iframe, where their scripts run: the site analysis draws its charts and
running total in SVG, and the Heat-as-a-Service scene is an isometric SVG
drawn by a small projector in the page (`P(x, y, z)` to screen, a `box()` of
three faces, painted back to front), with the two layouts as groups that fade
in and out. The site analysis takes its usage, unit rates, RED Plus benefit and
£2.39/kVA/month capacity rate from tem's example quote (RED Plus customer
guide, May 2026); the site's capacity, peaks and power factor are invented and
say so. The HaaS figures are physics only — no prices — and its 95% heat
recovery for layout A is the heat-network demonstrator's ratio (250 kWe in,
237 kWth out). The landing cards' frames are shots of these pages (Tier 1 a
composite of its capacity chart and running total) and the investor pack's
Heat Network 3D frame, so re-shoot them after a page changes. The BLOX
wordmark on the landing page is the 10-second brand animation, keyed off its
background, held at a steady size (the source eases out of a 5% zoom), cleaned
of video grain and looped as a 12 fps animated WebP on white (about 140 kB);
visitors with reduced motion turned on get a still of the resting logo.

The SRV builder also lifts the 12 survey photographs out of
`srv_contractor.html`, re-encodes them to WebP and wires them onto the 3D
scene's asset pins, so the 3D sim and the survey can never disagree about the
site record — rebuild it after any change to the contractor atlas's photos or
captions. It needs Pillow.

It reads the **contractor** atlas deliberately: `srv_atlas.html` is the
minimalist client build and carries only a few exterior shots, so pointing the
builder at it would quietly strip the 3D sim's photography.

## Run locally

    pip install -r requirements.txt
    streamlit run app_srv_atlas.py
    streamlit run app_srv_contractor.py
    streamlit run app_srv_electrical.py
    streamlit run app_bryn_atlas.py
    streamlit run app_kld_atlas.py
    streamlit run app_ihn_atlas.py
    streamlit run app_moray_atlas.py
    streamlit run app_kh_atlas.py
    streamlit run app_srv_3d_sim.py
    streamlit run app_investor_demo.py
    streamlit run app_peaker_3d.py
    streamlit run app_peaker_demo.py
    streamlit run app_investor_demo_aus.py
    streamlit run app_investor_portal.py
    streamlit run app_generator_demo.py
    streamlit run app_business_demo.py
    streamlit run app_electricity_portrait.py
    streamlit run outreach/app_outreach.py

## Deploy

Deploy on Streamlit Community Cloud pointing at the app's `app_*.py` entry file.
This repo is public, so apps deploy as public apps — unlimited and free. One app
per entry file, each with its own custom subdomain:

| Entry file | URL |
| --- | --- |
| `app_investor_demo.py` | `investor-demo.streamlit.app` |
| `app_investor_demo_aus.py` | `investor-demo-aus.streamlit.app` |
| `app_peaker_3d.py` | `peakerplant-3d.streamlit.app` |
| `app_investor_portal.py` | `investor-insight.streamlit.app` — linked from the members-only area of the Wix investor portal |
| `app_ihn_atlas.py` | `ihn-atlas.streamlit.app` — the client-facing IHN Atlas, with Heat Network 3D at `?view=3d` |
| `app_bryn_atlas.py` | `bryn-atlas.streamlit.app` — the client-facing Bryn Atlas, with the 3D Site Model at `?view=3d` and the Compute Render at `?view=compute` |
| `app_srv_atlas.py` | `srv-atlas.streamlit.app` |
| `app_srv_electrical.py` | `srv-electrical.streamlit.app` |
| `app_electricity_portrait.py` | `electricity-portrait.streamlit.app` |

`app_peaker_demo.py` is ready to deploy and has no subdomain yet — add its row
above once one is claimed. So is `app_generator_demo.py`, the generator pack;
`generator-demo.streamlit.app` matches the investor pack's naming. Once it is
live, add its row above. The same goes for `app_business_demo.py`, the business pack
(`business-demo.streamlit.app` would match).
And for `outreach/app_outreach.py`, the outreach strategy: set the main file path
to `outreach/app_outreach.py` (`renewablox-outreach.streamlit.app` would suit).
`app_kh_atlas.py`, the Keith & Huntly Atlas, is ready to deploy too
(`kh-atlas.streamlit.app` would match the other atlases); it is an internal
decision page that draws on a Savills report marked Sensitive, so share its
link with the team rather than publicly.
SRV Electrical sets Paktronic's quote against what RenewaBlox needs, so the
same goes for its link: share it with the people working on the connection.
The IHN and Bryn atlases serve their models with all of their data at
`?view=3d` (and Bryn's compute render at `?view=compute`), so their links are for the client, not the public demo's footing.
There is no keep-awake job: an app sleeps after a spell with no visitors, and
the next visitor wakes it (it takes about a minute). For the portal app, set
`PORTAL_PASSCODE` in the app's secrets on Streamlit Cloud to lock it (the code
never lives in this repo; `.streamlit/secrets.toml` is git-ignored), then run
`python portal_key.py <code>` and put the printed `?k=…` on the end of the app's
URL behind the portal's button (a button that opens the app in a new tab is the
best home for a full-screen 3D scene; the pack also works inside a Wix "Embed a
site" element with `?embed=true&k=…`, because its own links carry the key on and
do not depend on the cookie). Rotate the code to expire every old link.

## Eunice

`eunice/` is the Eunice price app (`app.py` in RenewaBlox/Eunice-Platform), copied
here so it can deploy as a public app. Only the runtime came across: the app, the
modules it imports and the slim database `data_lite.sqlite` (tariffs, predictions,
weather and grid forecasts, the scorecard). The ingest, the model training and the
rebuilt engine stay in Eunice-Platform, whose *Daily refresh* workflow rebuilds
`data_lite.sqlite` at about 09:45 and 16:35 UTC. Make changes to the app here; when
the app changes in Eunice-Platform, copy it across again (it is `eunice/app_eunice.py`
here, with the `data_source` call added under the database-path block).

The committed `data_lite.sqlite` is a snapshot of 10 November 2026, so the forecast
stays current only if the app is given a token: set `EUNICE_DATA_TOKEN` in the app's
Streamlit secrets to a fine-grained GitHub token with read-only **Contents** access to
RenewaBlox/Eunice-Platform, and `data_source.py` downloads the latest
`data_lite.sqlite` from that repository at most every 30 minutes and swaps it in
into a working copy in the system temp directory (seeded from the committed snapshot,
and kept across redeploys, which restore the snapshot in the checkout). If the download
fails, or there is no token, the app serves what it has, and when the latest model run
is more than 36 hours old the page says the forecast is out of date and why. Live prices for day 1
come from the public Octopus API either way.

Deploy it on Streamlit Community Cloud from this repository with main file
`eunice/app_eunice.py` (Python 3.12). Streamlit reads `eunice/requirements.txt` (the
runtime packages only, no scikit-learn or LightGBM) and `eunice/.streamlit/config.toml`
(the light green Eunice theme) beside the entry script. To keep the
`eunice.streamlit.app` address, delete the old private app first, then claim the
subdomain for the new one under **Settings → General**.
