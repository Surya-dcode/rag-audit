---
id: billing-workspace-settings
title: Workspace settings: name, logo, time zone and week start
category: billing
---
# Workspace settings: name, logo, time zone and week start

General workspace settings control how your workspace looks and how dates and times are calculated for everyone in it. Only the Owner and Admins can change them, in **Settings > Workspace > General**.

## Workspace name

The name appears in the workspace switcher, in emails Fernhill sends to your team, and on invoices unless you set a separate company name in **Invoice details**. It can be up to 50 characters long. Renaming the workspace does not change its URL.

## Workspace URL

The workspace URL is app.fernhill.example/w/ followed by your slug. To change the slug, click **Change URL**. Slugs must be 3 to 40 characters of lowercase letters, numbers and hyphens, and must not already be taken.

You can change the slug once every 30 days. The old URL redirects to the new one for 90 days, after which anyone else can claim it. Update bookmarks and any links you shared with clients. API requests and webhooks are not affected, because they use the workspace ID rather than the slug.

## Logo

Upload a logo to replace the default initials in the sidebar, in guest invitation emails and on exported reports.

- Formats: PNG, JPG or SVG.
- Maximum file size: 2 MB.
- Minimum size: 256 x 256 pixels. Square images work best; other shapes are centred and cropped.

The logo does not count toward workspace storage. To remove it, click **Remove logo**.

## Default time zone

The workspace time zone is used for due dates, reminders, timesheet periods, scheduled reports and the moment a trial or plan change takes effect. New members inherit it. Each user can override it for themselves in **Profile > Preferences > Time zone**, which changes how times are shown to them but not when workspace-level events happen.

Changing the workspace time zone does not move existing due dates. A task due at 17:00 stays due at 17:00 in the new time zone.

## Week start

Weeks start on Monday by default. You can change the week start to Sunday or Saturday. The setting controls calendars, the Timeline view, weekly reports and timesheet weeks.

If you change the week start, timesheets that have already been submitted or approved are not changed. The new week start applies from the next full week, so there may be one shorter or longer timesheet period during the switch.

## Date and number formats

Choose a date format (for example 31/12/2026 or 12/31/2026) and a decimal separator for durations and rates. Users can override the date format in their profile.

## Who can see these settings

Members and guests can see the workspace name and logo, but not the settings page. If **Settings > Workspace** is missing from your menu, you are not an Admin.
