PLAINROOT OBS STUDIO COLLECTION
Linux / OBS Studio / 1920 x 1080

1. Extract this ZIP to a permanent folder.
2. Open a terminal in that folder and run: python3 prepare.py
3. In OBS choose Scene Collection > Import and select Plainroot-dark.json
   and/or Plainroot-light.json. Switch collections from the Scene Collection menu.
4. In Settings > Video set Base (Canvas) Resolution to 1920x1080.
5. In Live Development configure Desktop Capture (configure) for your screen.
   The default source targets Linux Wayland/PipeWire. If unavailable, replace
   it with Screen Capture (XSHM) or another capture source on your system.
6. Configure Webcam and Microphone in their source properties. Live Development
   and Application Showcase each have a separate Webcam scene with a mirrored
   inset. Check audio meters and disable duplicate global audio devices in
   Settings > Audio if needed.
7. The three Just Chatting scenes share a chat browser and microphone. Choose
   Webcam, Desktop, or DesktopWebcam for a desktop view with a camera inset.
   Theme-specific chat CSS is embedded and also supplied in assets/.
8. Debug Session and Debug Session Webcam share Plainroot Debug Session Feed.
   Set the Browser Source URL to your debug session's display feed. The webcam
   variant overlays the same mirrored inset used in the other activity scenes.
9. Test the 12 scenes and their transitions before going live.

Starting Soon is static; no countdown is configured. Hardware sources require local configuration. The baseline Twitch CSS was reported working by the user. The new animation and light palette are not live-tested;
Twitch may change its page selectors or show consent/login prompts. No streaming credentials are included. Artwork is
based on approved Plainroot OS wallpapers and identity assets. The two themes
are separate collections. If you move the folder, rerun prepare.py and reimport.
OBS itself was not available for runtime testing. JSON and artwork paths were
checked programmatically; source availability depends on OBS build and plugins.
