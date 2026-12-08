---
id: admin-encryption
title: Encryption at rest and in transit
category: admin
---
# Encryption at rest and in transit

Fernhill encrypts your data both while it moves across the internet and while it is stored on our servers. Encryption is on for every workspace on every plan, and there is nothing you need to turn on.

## In transit

All connections to app.fernhill.example, api.fernhill.example and the desktop and mobile apps use TLS 1.2 or higher. Older protocols, including TLS 1.0 and 1.1, are refused. Our domains use HTTP Strict Transport Security (HSTS), so browsers never connect without encryption. Webhooks are only sent to URLs that start with https://.

## At rest

Databases, file attachments, search indexes and backups are encrypted with AES-256. Encryption keys are stored in a managed key service separate from the data and are rotated every 12 months. Backups are taken every 6 hours and kept for 35 days, encrypted in the same way.

## Passwords and secrets

Passwords are never stored in readable form; we store only a salted bcrypt hash. Two-factor secrets and integration tokens, such as the token for your Slack or QuickBooks connection, are also encrypted separately at the field level, so they stay protected even inside a database backup.

## Files shared by link

When you share an attachment by public link, the link contains a long random token and can be turned off at any time. Anyone who has the link can download the file, so treat public links like passwords and turn them off when you no longer need them.
