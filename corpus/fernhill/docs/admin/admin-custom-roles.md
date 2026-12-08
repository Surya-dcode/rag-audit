---
id: admin-custom-roles
title: Create and manage custom roles
category: admin
---
# Create and manage custom roles

Custom roles let you build a role that sits between the built-in ones, with exactly the permissions a group of people needs. Custom roles are available on the Business and Enterprise plans.

## How custom roles work

Every custom role starts from a base role, either Member or Guest, and you then switch individual permissions on or off. There are 24 permissions to choose from, grouped into Projects, Tasks, Time tracking, Reports and Administration. A custom role based on Guest stays free and still cannot see projects it is not invited to, no matter which permissions you add. A workspace can have up to 20 custom roles.

## Create a custom role

1. Go to **Settings > Members > Roles**.
2. Click **Create role** and give it a name and an optional description.
3. Choose the base role (Member or Guest).
4. Turn on the permissions you want, such as "Approve timesheets", "View audit log" or "Manage integrations".
5. Click **Save role**, then assign it to people from the member list.

## Editing and deleting

Changes to a custom role apply to everyone who has it within a few seconds. The built-in Owner and Admin roles cannot be edited or copied. Before you can delete a custom role, you must move everyone who has it to another role; the **Delete role** button stays disabled while the role is in use.

## If you leave the Business plan

When a workspace downgrades to Team or Free, custom roles are archived and everyone who had one goes back to that role's base role. If you upgrade again within 90 days, the archived roles and their assignments are restored automatically.
