---
id: admin-allowed-email-domains
title: Allowed email domains and domain capture
category: admin
---
# Allowed email domains and domain capture

Allowed email domains let people from your company join your workspace without a personal invitation. Domain capture goes further and brings every Fernhill account that uses your domain under your workspace's control.

## Allowed email domains

Admins can add domains under **Settings > Members > Allowed domains**. When someone signs up or signs in with a verified email address at one of those domains, they see your workspace on the welcome screen and can join it as a Member in one click. You can add up to 20 domains. Public email providers such as gmail.com or outlook.com cannot be added. Allowed domains are available on all paid plans.

Each person who joins this way takes a paid seat. To review joins before they happen, turn on **Require admin approval**, and Admins will get a request to approve or decline each one.

## Verify your domain

Before a domain works, you must prove you own it:

1. Click **Add domain** and type the domain, for example agency.example.
2. Copy the TXT record that Fernhill shows (it starts with fernhill-verification=).
3. Add the record at your DNS provider.
4. Click **Verify**. Fernhill checks every hour for 72 hours, so you can close the page.

## Domain capture

Domain capture is available on the Business and Enterprise plans. Once it is turned on for a verified domain, anyone who creates a new Fernhill account with that domain is placed directly in your workspace and cannot create a separate workspace. People who already have accounts with that domain get an email asking them to join; after 30 days, Admins can move the remaining accounts in from **Settings > Members > Domain capture**. Content in other workspaces those people belong to is never moved or deleted.
