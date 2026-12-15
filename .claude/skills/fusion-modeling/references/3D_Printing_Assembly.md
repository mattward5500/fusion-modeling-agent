# 3D printing and prototype assembly

Use this workflow for physical builds where printed parts must fit together or around real hardware. The default scope is filament printing (FFF/FDM). For resin, powder, or other processes, replace these process assumptions with guidance for the actual machine, material, and supplier. Keep the Fusion timeline and critical dimensions editable.

## 1. Confirm constraints and hardware

- Record printer model, **usable** build volume, nozzle, material, intended load/temperature, support policy and accessible faces. Use actual slicer limits, not nominal bed dimensions alone. Keep assumptions explicit where the printer or hardware isn't known.
- Identify the exact board/revision, sensor, connector, cable plug, switch and fastener. Prefer manufacturer STEP or drawings for the exact part; record manufacturer, part number/revision, source, and any offsets or simplifications. Where real CAD can't be sourced, use dimensioned envelopes and mark missing dimensions for measurement. Do not invent a part file or fit.
- Include keep-out volumes for plugs and fingers, cable insertion/removal, bend radius and strain relief, soldered leads, standoffs, clips or screws, driver access, and moving parts. Plan how each item gets into and back out of the shell. Add ports, sensor windows or vents only when needed and justify placement by access, function or airflow.

## 2. Design the print split and assembly together

- Sketch the assembly order first. Identify the master datum, split seams, insertion directions, index features, and service/removal access. Check that every piece fits the build volume in its chosen orientation, including supports/brim where needed. Protect critical faces and avoid seams across important load paths unless addressed.
- Prefer printable alignment features (pegs, keyed slots, seams, tongue-and-groove, or suitable snaps) where they improve the assembly. Check approach clearance, accidental reversal, strength in the layer direction, and whether the joint can be opened again. Make alignment and retention separate where practical; never force an assembly sequence that traps a board or harness.
- When screws or inserts are better, specify real, commonly available hardware and record its standard, size, thread pitch/TPI, length and vendor part number. Prefer exact supplier STEP; otherwise use clearly marked simplified envelopes. Check engagement, insert or boss geometry, head and driver clearance, and assembly order. Do not assume a printed thread matches a fastener because the CAD visually aligns. Use full thread geometry only when needed and check against the selected process.
- Use named parameters for wall, joint gap, peg diameter, hole allowance, cable gap and mounting offsets. Explicitly distinguish per-side clearance from total or diametral clearance. Keep tolerances adjustable, not universal numbers. Print a small coupon with the intended orientation, material and slicing settings before claiming fit.

## 3. Validate and hand off

- In Fusion, check constraint intent, timeline health, parameter changes, interference, and assembly sweeps with plugs, cables and hardware. Check each individual body's build envelope. Separately check slicer placement/supports and a physical fit coupon; neither of those is implied by a clean CAD recompute.
- Deliver a named component/parameter list, assembly sequence, exact hardware/source list with confidence labels, and pending measurements. If geometry was built, provide editable Fusion design and export print parts separately by name (3MF when the slicer supports it, STL with units stated otherwise). Never claim a print, fit, strength or thermal result without the corresponding check.
- Record **CAD checked**, **slicer checked**, and **physically tested** independently. If live Fusion or a slicer is unavailable, deliver an editable feature plan and label geometry, exports and validation as pending.

### Example: optical harp frame

Model the emitter and receiver pockets from measured parts or verified drawings. Align opposite sensor axes; keep wire paths open during assembly. Where the controller sits outside this shell, reserve a harness exit and strain relief rather than adding a controller bay. Choose the print split and opening sequence around the harness and hardware. See the companion [Arduino prototyping repo](https://github.com/mattward5500/arduino-prototyping-agent) for separate wiring and firmware context; a wiring plan is not a measured sensor geometry source.

### References
- [Prusa: Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135)
- [SPIROL: Threaded inserts for plastics](https://www.spirol.com/product/threaded-inserts-for-plastics/)
- [Arduino UNO R4 WiFi: official hardware documents](https://docs.arduino.cc/hardware/uno-r4-wifi/)
- [Adafruit #2168: product specs and linked datasheet](https://www.adafruit.com/product/2168). Verify actual dimensions and lead lengths where vendor sources differ.
