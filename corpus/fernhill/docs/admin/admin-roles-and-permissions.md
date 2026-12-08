---
id: admin-roles-and-permissions
title: Roles and permissions overview
category: admin
---
# Roles and permissions overview

Every person in a Fernhill workspace has exactly one workspace role: Owner, Admin, Member or Guest. The role decides what someone can see and change across the whole workspace, while project permissions decide what they can do inside a particular project. This article explains the four built-in roles and how they work together with project access.

## The four built-in roles

- **Owner**: there is exactly one Owner per workspace. The Owner can do everything an Admin can, and is the only person who can delete the workspace or transfer ownership to someone else.
- **Admin**: manages members, security settings, integrations and billing. Admins can see every project in the workspace, including private ones, and can restore items from Trash.
- **Member**: the standard role for people on your team. Members can create projects, join public projects, track time and submit timesheets. Each Member counts as a paid seat on paid plans.
- **Guest**: for clients, freelancers and other outside collaborators. Guests are free and see only the projects they are invited to.

## What each role can do

| Action | Owner | Admin | Member | Guest |
|---|---|---|---|---|
| Invite members | Yes | Yes | If allowed | No |
| Create projects | Yes | Yes | Yes (default) | No |
| See the member directory | Yes | Yes | Yes | No |
| Change security settings | Yes | Yes | No | No |
| Manage billing | Yes | Yes | No | No |
| Delete the workspace | Yes | No | No | No |

## Project-level permissions

Inside a project, each person has one of three project permissions: **Full access**, **Can edit** or **Can comment**. The project creator gets Full access automatically. Full access lets someone change project settings, archive the project and manage who is on it. Can edit allows creating, editing and completing tasks. Can comment is read-only apart from comments and reactions. The workspace role sets a ceiling: a Guest can be given Can edit on a project but never Full access.

## Changing someone's role

1. Go to **Settings > Members**.
2. Find the person and open the menu next to their name.
3. Choose **Change role** and pick the new role.
4. Confirm. The change applies immediately and the person sees their updated access the next time a page loads.

Only the Owner can promote someone to Admin or demote an Admin. Admins can switch people between Member and Guest. When a Member becomes a Guest, they lose access to every project they were not explicitly added to, and their paid seat is released at the start of the next billing cycle.

## Restricting who can invite or create projects

By default, Members can invite other Members and create projects. Admins can turn either of these off under **Settings > Members > Member permissions**. When "Members can invite people" is off, Members can still request an invite, which sends a notification to all Admins for approval.

## Need something in between?

On the Business and Enterprise plans you can define custom roles with a hand-picked set of permissions, for example a "Finance" role that can approve timesheets but cannot create projects. See the custom roles article for details. To hand the whole workspace to someone else, see the article on transferring workspace ownership.
