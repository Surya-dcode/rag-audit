---
id: projects-permissions-and-private-projects
title: Project permissions and private projects
category: projects
---
# Project permissions and private projects

Project permissions control who can see a project and what they can do in it. They work on top of workspace roles: a person's workspace role (Owner, Admin, Member or Guest) sets what they can do across the workspace, and their project access level sets what they can do inside a particular project.

## Project access levels

| Access level | What it allows |
|---|---|
| Full access | Everything in Can edit, plus changing project settings, managing members, archiving and deleting the project |
| Can edit | Create, edit, move and delete tasks, comment, upload files and log time |
| Can comment | View tasks, comment and upload files to comments, but not change task fields |
| Can view | View tasks, comments and files only |

Guests can be given Can edit, Can comment or Can view, but never Full access.

## Workspace projects and private projects

Every project has a visibility setting in **Project settings > Members > Visibility**.

- **Workspace**: every Member and Admin in the workspace can find and open the project. They get the project's default access level, which is Can edit unless the project owner changes it. Guests still need an invitation.
- **Private**: only people who have been invited can see the project. It doesn't appear in search, the sidebar or the project list for anyone else.

Private projects are available on Team, Business and Enterprise plans. On the Free plan every project is a Workspace project.

## Make a project private

1. Open the project and go to **Project settings > Members**.
2. Under **Visibility**, choose **Private**.
3. Check the member list. Anyone not on it loses access as soon as you save.
4. Click **Save**.

People who lose access are removed as followers of the project's tasks, but they stay as assignees on any task they were assigned. Those tasks are hidden from their My tasks page until they're invited back.

## Invite people to a project

Click **Share** in the top right of the project, type names or email addresses, choose an access level and click **Invite**. Typing an email address that isn't in the workspace invites that person to the workspace as a Guest, limited to this project.

## Admins and private projects

Admins can't see a private project unless they are invited. The workspace Owner can see every project's name in **Settings > Projects** and can add themselves to any private project; when they do, the project owner gets a notification.

## Custom roles (Business and Enterprise)

On Business and Enterprise plans, Admins can create custom project roles in **Settings > Roles**, for example a "Client reviewer" who can comment and change status but can't edit other fields. Custom roles appear alongside the four standard access levels when you invite people.

## Troubleshooting access

If someone says they can't find a project, check whether it's private and whether they're on its member list. If they can open it but can't add tasks, their access level is probably Can comment or Can view. Archived projects are read-only for everyone, whatever their access level.
