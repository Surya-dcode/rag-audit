---
id: time-idle-detection
title: Idle detection
category: time
---
# Idle detection

Idle detection notices when you walk away from your computer with a timer still running and asks what to do with that time. It is available only in the Fernhill desktop app, because a browser tab cannot tell whether you are using your keyboard and mouse. The mobile apps and the web app do not detect idle time.

## How it works

When a timer is running and there has been no keyboard or mouse activity for the idle threshold, the desktop app marks the start of the idle period. As soon as you come back, a prompt shows how long you were away and offers four choices:

- **Keep idle time**: the timer keeps all the time, including the idle minutes.
- **Discard idle time and continue**: the idle minutes are removed and the timer keeps running.
- **Discard idle time and stop**: the idle minutes are removed and the timer stops at the moment you went idle.
- **Add idle time as a new entry**: the idle minutes become a separate entry so you can assign them to another project, such as a meeting away from your desk.

## Change the idle threshold

The default threshold is 10 minutes. Change it in the desktop app under **Preferences > Idle detection**, where you can pick any value from 5 to 60 minutes or switch idle detection off.

## Enforce idle detection for the workspace

On the Business and Enterprise plans, Admins can turn on **Settings > Time tracking > Enforce idle detection**. Members then cannot switch idle detection off in their desktop app, although they can still choose their own threshold within the allowed range.

If you ignore the prompt, the timer keeps running, and the workspace's auto-stop rule still applies.
