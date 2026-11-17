# Port Meridian Keeper app

A single-page web app for playing the campaign with an AI Keeper on claude.ai.

- `keeper_app.html`: page source (UI, Keeper instructions, companion, save flow).
- `build.py`: packs the rules, Keeper doctrine, `09_STATE/CURRENT_CAMPAIGN_STATE.md` and the reference library into `dist/port_meridian_keeper.html`.
- `dist/port_meridian_keeper.html`: the built page that gets published.

Rebuild after changing any repository source: `python 11_APP/build.py`, then republish.

This is out-of-game tooling. It reads repository files and never edits them. The app's
"Save checkpoint" writes a new CURRENT_CAMPAIGN_STATE.md for you to review, copy or
download. Committing it to `09_STATE/` stays a separate, explicit step.

The built page contains Keeper-only material, so don't share it with other players.
