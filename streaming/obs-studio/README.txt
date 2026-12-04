PLAINROOT OBS STUDIO COLLECTION v1.3
Linux / OBS Studio / 1920 x 1080

1. Extract this ZIP to a permanent folder.
2. Open a terminal in that folder and run: python3 prepare.py
3. In OBS choose Scene Collection > Import and select Plainroot-dark.json
   and/or Plainroot-light.json. Switch collections from the Scene Collection menu.
4. In Settings > Video set Base (Canvas) Resolution to 1920x1080.
5. In Live Development configure Desktop Capture (configure) for your screen.
   The default source targets Linux Wayland/PipeWire. If unavailable, replace
   it with Screen Capture (XSHM) or another capture source on your system.
6. Configure Webcam and Microphone in their source properties. The webcam
   is hidden by default in Live Development; click its eye to enable it.
   The microphone is included in live scenes only. Disable duplicate global
   audio devices in Settings > Audio if needed. Check meters before streaming.
7. Just Chatting — Webcam and Just Chatting — Desktop share the same chat
   browser and microphone. Chat Browser is configured for alexinasra Twitch chat and enabled in both scenes.
   Theme-specific CSS is embedded and also supplied in assets/. Desktop uses the existing desktop capture, with
   no webcam source. Each theme now has seven scenes.
8. Test recording and scene transitions before going live.

Starting Soon is static; no countdown is configured. Hardware sources require local configuration. The baseline Twitch CSS was reported working by the user. The new animation and light palette are not live-tested;
Twitch may change its page selectors or show consent/login prompts. No streaming credentials are included. Artwork is
based on approved Plainroot OS wallpapers and identity assets. The two themes
are separate collections. If you move the folder, rerun prepare.py and reimport.
OBS itself was not available for runtime testing. JSON and artwork paths were
checked programmatically; source availability depends on OBS build and plugins.
