---
id: integrations-slack-commands
title: Slack slash commands
category: integrations
---
# Slack slash commands

The /fernhill slash command lets you create tasks, check your work and control your timer without leaving Slack. Before using any command except /fernhill help and /fernhill link, you need to link your Slack account to your Fernhill account.

## Commands

| Command | What it does |
|---|---|
| /fernhill task Title #project-key | Creates a task in the project with that key and assigns it to you |
| /fernhill mytasks | Lists up to 10 of your open tasks, soonest due date first |
| /fernhill timer start Task-key | Starts your timer on a task |
| /fernhill timer stop | Stops your running timer and saves the time entry |
| /fernhill link | Links your Slack account to Fernhill |
| /fernhill help | Shows the list of commands |

If you leave out the project key when creating a task, it goes to your personal **My Tasks** inbox and you can move it later. Add a due date with a word at the end of the command, for example "/fernhill task Send proposal #ACME friday".

## Turn a message into a task

Hover over any Slack message, click the three-dot menu and choose **Create Fernhill task**. A form opens with the message text as the task description and a link back to the original message. Files attached to the message are not copied into the task.

## Responses only you can see

Command responses are visible only to you, unless you add the word "share" at the end, in which case the result is posted to the channel. Tasks created from private projects are never shared to the channel even with "share".

## Common errors

- "Link your Fernhill account first": run /fernhill link and complete the steps.
- "Project not found": the project key is wrong or you are not a member of that project.
- "Timer already running": stop the current timer before starting a new one.
