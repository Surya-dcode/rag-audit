---
id: integrations-email-to-task
title: Create tasks by email
category: integrations
---
# Create tasks by email

Every project in Fernhill has its own email address. Forward or send an email to it and Fernhill creates a task from the message. Email-to-task is available on the Team plan and above.

## Find a project's address

Open the project and go to **Project settings > Email to task**. The address has the format project-name.code@in.fernhill.example, where the code is a random four-character string, for example acme-website.k7q2@in.fernhill.example. Click **Copy** to copy it. The random code makes the address hard to guess; if the address leaks, click **Regenerate address** and the old one stops working immediately.

You also have a personal address shown at **Profile > Email to task**, in the format tasks.code@in.fernhill.example. Emails sent there become tasks in your **My Tasks** inbox and are assigned to you.

## How the email becomes a task

- The subject line becomes the task title. "Fwd:" and "Re:" prefixes are removed.
- The body becomes the task description. Signatures and quoted reply history below the first reply marker are trimmed.
- When you forward an email, the original sender's name and address are saved at the top of the description.
- The task is created by, but not assigned to, the person who sent the email, unless you add an assignee with a subject tag.

## Subject tags

Add tags in square brackets at the end of the subject to set fields. Tags are removed from the title.

- [due: friday] or [due: 2026-12-20] sets the due date.
- [assign: name@company.com] assigns a workspace member.
- [priority: high] sets priority to low, medium, high or urgent.

For example, "Update homepage banner [due: friday] [priority: high]".

## Attachments

Attachments are added to the task as files. Each attachment must be within your plan's maximum file size, and an email can include up to 20 attachments. The whole email, including attachments, can be at most 30 MB, because larger messages are rejected by most mail servers before they reach Fernhill. Attachments that are too large are skipped and a comment on the task lists the skipped file names. Inline images in the body are saved as attachments and shown in the description. Calendar invitations (.ics files) are attached but not turned into events.

## Who can send

By default only workspace members can email a project's address, matched by the sender's email address. Messages from anyone else are bounced with "Sender is not a member of this workspace". Project Admins can turn on **Accept emails from anyone** to allow external senders, for example a client support inbox; tasks from outside senders are created by the Fernhill Bot user.

## Reply to add comments

Replying to a Fernhill notification email adds your reply as a comment on that task. This uses the reply-to address in the notification, not the project address.

## Troubleshooting

If an email does not create a task within 5 minutes, check that the sender address matches a workspace member, that the address was not regenerated, and that the email is under 30 MB. Bounced messages include the reason in the reply from mailer@fernhill.example.
