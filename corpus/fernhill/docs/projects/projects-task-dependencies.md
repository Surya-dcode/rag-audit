---
id: projects-task-dependencies
title: Task dependencies
category: projects
---
# Task dependencies

A dependency links two tasks so that one can't start or finish until the other does. The task that has to happen first is the predecessor, and the task that waits is the dependent (sometimes called the successor). Dependencies show as arrows in Timeline view and as a **Blocked by** list in the task detail panel.

## Dependency types

Fernhill supports four dependency types:

| Type | Meaning |
|---|---|
| Finish to start (FS) | The dependent can start once the predecessor finishes. This is the default. |
| Start to start (SS) | The dependent can start once the predecessor starts. |
| Finish to finish (FF) | The dependent can finish once the predecessor finishes. |
| Start to finish (SF) | The dependent can finish once the predecessor starts. |

On the Free plan only Finish to start dependencies are available. Team, Business and Enterprise workspaces can use all four types.

## Add a dependency

1. Open the dependent task.
2. In the **Dependencies** section, click **+ Add predecessor**.
3. Search for the predecessor by title or task ID.
4. Choose the type and, if you need one, a lag.
5. Click **Add**.

In Timeline view you can also drag from the dot at the end of one bar to the start of another. A task can have up to 50 dependencies.

Lag adds a gap between the linked dates and is measured in working days. Lag can be anywhere from -365 to 365 days; a negative lag (lead time) lets the dependent start before the predecessor finishes.

## What happens when a predecessor moves

Each project has an **Auto-shift dependent tasks** setting in **Project settings > Dates**. It is on by default for new projects.

When auto-shift is on and you move a predecessor later, Fernhill pushes every dependent task later by the same number of working days, keeping the lag. The change ripples down the whole chain, so the dependents of those dependents move too. Moving a predecessor earlier does not pull its dependents earlier unless you also turn on **Move dependents earlier too** in the same settings page.

When auto-shift is off, nothing moves on its own. Instead, the arrow between the two tasks turns red, and the dependent task shows a "Date conflict" warning until you fix the dates yourself.

Dependents that are already completed are never moved.

## Blocked tasks

A task with an unfinished Finish to start predecessor shows a grey **Blocked** badge. You can still change its status or complete it; Fernhill shows a warning but does not stop you.

## Loops and cross-project links

Fernhill does not allow circular chains. If adding a link would make a task depend on itself, directly or through other tasks, you see "This dependency would create a loop." Recurring tasks can't have dependencies.

Dependencies between tasks in different projects are available on the Business and Enterprise plans. On other plans both tasks must be in the same project.
