---
id: time-desktop-timer-app
title: The Fernhill desktop timer app
category: time
---
# The Fernhill desktop timer app

The Fernhill desktop app keeps a timer in your menu bar (macOS) or system tray (Windows and Linux), so you can start and stop tracking without opening a browser tab. It syncs with the same account and the same running timer as the web and mobile apps.

## System requirements and download

The desktop app runs on macOS 12 or later, Windows 10 or later, and Ubuntu 22.04 or later (as a .deb package). Download it from **app.fernhill.example/downloads** and sign in with your Fernhill account. If your workspace uses SAML single sign-on, the app opens your browser to finish signing in.

## What the desktop app does

- Starts and stops timers, with a searchable list of your recent projects and tasks.
- Shows the running time in the menu bar or tray icon.
- Detects idle time and asks what to do with it (the web app cannot do this).
- Sends an optional reminder if you have not tracked anything by 10:00 AM on a working day.

The global shortcut **Cmd+Shift+Space** on macOS or **Ctrl+Shift+Space** on Windows and Linux opens the timer from any application. You can change it in **Preferences > Shortcuts**.

## Working offline

If you lose your connection, the desktop app keeps tracking and stores finished entries on your computer. It holds up to 7 days of offline entries and uploads them automatically when you reconnect. Entries that fall in a period that was locked while you were offline are rejected, and the app lists them under **Unsynced entries** so you can copy the details to your manager.

## Updates

The app checks for updates when it starts and once a day after that. Versions older than 6 months stop syncing and show "Please update Fernhill to keep tracking."
