# WellForge · Completion Studio

An interactive concept-level vertical cased-hole completion editor. The central viewport is a custom canvas renderer with projected cylindrical geometry, cutaway orbit, schematic mode, exploded view and a playback timeline. Python/Streamlit hosts a self-contained HTML/CSS/JavaScript workstation. Geometry calculations and editing run locally in the browser, not on an AI service. No third-party JavaScript libraries or network assets are needed.

## Try locally
Open `wellforge.html` in a modern browser. Or install `requirements.txt` and run `streamlit run app.py`.

## Streamlit Community Cloud
Create a GitHub repository, put `app.py`, `requirements.txt`, `wellforge.html`, and `README.md` in the repository root, then deploy `app.py` from the `main` branch.

## Workflow
- Select a casing or completion component from the tree. Enter its body OD, ID, maximum running OD (including relevant connections), top/base measured depth, and casing drift ID where applicable. Add/remove components, and change the perforated interval.
- Drag to orbit the 3D cutaway; scroll to zoom; use focus, fit, explode or 2D schematic. Play or scrub the illustrative string deployment timeline.
- Save and reopen a design using JSON; export a vector SVG schematic.

## Calculations and limitations
- Dimensions in inches; depths in metres MD. The example dimensions are illustrative inputs, not a verified API or manufacturer catalog.
- Equipment diametral clearance = limiting supplied casing drift ID along the modeled path minus maximum running OD. Checks for continuous casing coverage along the path and positive clearance. Nested casing checks use the overlapping outer strings; open-hole running clearance is not assessed.
- Nominal tubing body volume = sum of pi/4 * ID² * length, with inch-to-m conversion. Nominal annular body volume over tubing intervals = sum of pi/4 * (innermost casing body ID² − tubing body OD²) * length over overlapping depth segments. Overlapping tubing intervals suppress these volumes; localized valves, packer displacement, connections and other changes in internal bore are not included.
- Positive geometric clearance is not a sufficient acceptance criterion. No design safety margin, load case, stress, burst, collapse, pressure rating, packer set diameter/range, centralization, actual running sequence, well barrier or well-control validation. No lateral geology, inclination, dogleg, drag or dynamics. The animation is illustrative, not a running simulation. Diameter and depth use independent scales and short tools are enlarged onscreen for visibility. Schematic export uses depth-scaled geometry and exaggerated diameter.
- Do not use this tool for operational decisions or as an approved well design. Use certified manufacturer data and qualified engineering review. Use authorized/synthetic inputs.

Background: SPE, [Hole geometry](https://onepetro.org/spe/general-information/1705/Hole-geometry), for casing dimensions, drift and connection clearances. No catalog dimensions are reproduced or represented as certified.

## v1.1 — Professional workstation

Three animation modes (completion running, exploded assembly, inspection sweep), smooth camera transitions, front/side/isometric presets, playback speed and scrubbing, presentation mode, and viewport PNG capture. Equipment symbols and formation hatching are schematic; the animation does not model running forces, tool actuation, fluid flow or actual operational timing. Existing engineering calculations are unchanged. JavaScript syntax and mocked canvas playback were checked; verify live browser behavior after redeployment.

## v1.3 — Environment and drilling visualization

The scene selector switches between an onshore rig, offshore platform, layered subsurface cutaway and neutral CAD viewport. All rig structures, ocean geometry, formation textures and lithology colors are procedural illustrations, not field data or depth-calibrated offshore infrastructure. The separate Drill view replaces the displayed completion with an illustrative drill string, BHA and bit. Flow shows directional circulation arrows only; no hydraulics, ROP, well-control, equipment fit or drilling loads are calculated for that illustration. The completion model, checks and exports remain unchanged. Eight mocked canvas scene/mode combinations were exercised; verify the deployed browser rendering before use.
