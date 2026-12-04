# Fusion Animation execution

Read this when applying a planned sequence in Autodesk Fusion.

## Interactive workspace

1. Open the intended revision or configuration. Confirm that independently moving parts are available as components and verify their positions in the assembled design. Switch to **Animation**, create a **Clean** storyboard and name it for the sequence. This starts from the home positions.
2. Set the opening view in the **Scratch Zone** or at **Time 0**. Components and views can be positioned there without recording timed actions. Keep the intended assembled starting positions. Move the playhead to a positive time when adding actions.
3. Use **Transform → Transform Components** to translate or rotate an identified component. Check the pivot and axis against the intended movement. Adjust the timing and duration of the resulting action bars. Use **Restore Home** when the sequence needs to return a component to its original position. Use visibility actions only when the narrative calls for a part to appear or disappear.
4. Use **View** recording for intended camera changes. A red indicator means view recording is active. Move to the desired time, orient the view, and confirm a View action appeared. Turn recording off for inspection so it does not add accidental camera moves. Scrub back through the sequence with the camera and component actions visible.
5. Use **Publish → Publish Video → Current Storyboard**. Set the intended dimensions or aspect ratio and save to a new local filename. Autodesk documents MP4 publishing on Mac. Verify the available format on the installed platform and play the saved file.

[Autodesk transforms](https://help.autodesk.com/cloudhelp/ENU/Fusion-Animate/files/GUID-4BEC0989-5316-44BE-8BB2-1A8F00626F4A.htm) · [Autodesk camera recording](https://help.autodesk.com/cloudhelp/ENU/Fusion-Animate/files/GUID-87C62FE6-4561-4599-8560-D758B787619F.htm) · [Autodesk publishing tutorial](https://help.autodesk.com/cloudhelp/ENU/Fusion-Animate/files/GUID-A3204116-91D7-4F57-B6DA-3CDF3C70C54E.htm)

## Connected tools and Fusion Python

- Inspect the tools exposed by the actual MCP session. Confirm the active document and whether the connector can create actions, inspect the storyboard and publish. Test on a scratch design before editing the target. Use the interactive workspace for missing steps when it is available.
- Autodesk documents `design.animationManager` with Animation workspace activation and storyboard access. Documented `Storyboard` controls include `playheadPosition` in seconds, view recording, playback and reversal. Autodesk labels some programmatic action-authoring methods, video input, and `publishVideo` as Preview. Confirm availability in the installed build before relying on them.
- API publishing captures the active graphics view and requires the Animation workspace to be active. Confirm video settings and actual output. If the API or tool cannot publish, use interactive Publish Video or hand off the verified storyboard and mark the export pending. Keep viewport animation distinct from a photorealistic video request.

[Autodesk Fusion MCP overview](https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm) · [AnimationManager](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_AnimationManager.htm) · [Storyboard](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Storyboard.htm) · [Publish Video API](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_AnimationManager_publishVideo.htm)
