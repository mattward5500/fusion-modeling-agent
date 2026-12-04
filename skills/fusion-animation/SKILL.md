---
name: fusion-animation
description: Create and publish a storyboard animation from an existing Autodesk Fusion model. Use for exploded views, assembly and service sequences, camera orbits, and product walkthrough videos.
---

# Animate a finished Fusion design

1. **Identify the model and the story.** Carry forward the design revision, configuration, component names, and validation status from modeling. Ask only for missing details that materially affect the result. Confirm the purpose, key events, requested runtime, and destination. Explain which parts are modeled when the job concerns a draft.
2. **Choose the right workspace.** Use Animation for component, visibility, and camera storytelling. Use Design joint or Motion Study tools if the task is to assess actual joint-driven motion. Use the rendering workflow for photorealistic stills or when a different video renderer has been explicitly selected and verified.
3. **Plan before recording.** Use [storyboard planning and review](references/Storyboard_Planning_and_Review.md). Check that each independently moved part is an identifiable component or occurrence. Choose a fixed reference component, track plausible movement paths, and plan where the viewer needs a hold. Preserve the assembled design. Use a new storyboard or an isolated copy for alternate sequences or structural changes.
4. **Build and preview the storyboard.** Check available Fusion controls. Use interactive Animation tools or documented Fusion Python support when present. Follow [Fusion Animation execution](references/Fusion_Animation_Execution.md) for the scratch zone, action timing, camera recording, and publishing. If execution is unavailable, deliver a timed storyboard and mark video production pending.
5. **Publish and verify.** Check playback before export. Inspect the exported file for actual duration, resolution, framing, component order, and an intact ending. Deliver the storyboard name and model revision, the video if produced, and any pending geometry or motion checks. Treat transforms as visual choreography and report separately any physical clearance or joint checks actually performed.

For an unspecified assembly presentation, propose an approximately 8-second clip with an assembled opening, two or three meaningful moves, and a final hold. Use a mostly fixed camera and a 16:9 output if those choices suit the project.

Example request: “Animate the current speaker. Hold on the finished exterior, remove the rear cover along its service direction, then reveal the modeled PCB and driver. End with a view that shows how the parts fit.”
