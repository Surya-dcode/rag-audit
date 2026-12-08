---
id: integrations-github
title: Link GitHub commits and pull requests to tasks
category: integrations
---
# Link GitHub commits and pull requests to tasks

The GitHub integration shows commits, branches and pull requests on the Fernhill tasks they relate to, and can close tasks automatically when a pull request is merged. It is available on the Team plan and above and works with GitHub.com, including GitHub Enterprise Cloud. GitHub Enterprise Server is not supported.

## Install the GitHub app

1. In Fernhill, go to **Settings > Integrations > GitHub** and click **Connect GitHub**.
2. Choose the GitHub organization or personal account to install the app on.
3. Select **All repositories** or pick specific repositories, then click **Install**.

You must be a Fernhill Owner or Admin, and you need permission to install apps on the GitHub organization. If you are not a GitHub organization owner, GitHub sends an install request to the owners and the integration stays inactive until they approve it. You can add or remove repositories later from the same page without reinstalling.

## Reference a task

Every task has a task key made of the project key and a number, such as WEB-142. The project key is 2 to 6 uppercase letters set in **Project settings > General**. To link GitHub activity to a task, include the task key in any of these places:

- A commit message
- A branch name, for example feature/WEB-142-login-page
- A pull request title or description

Task keys are matched without regard to case, so web-142 also links. Linked items appear in the task's **Development** panel with their status (open, draft, merged or closed), and the task's activity history records each link.

## Close tasks automatically

If a pull request title or description contains a closing keyword followed by a task key, the task is marked complete when the pull request is merged into the repository's default branch. The closing keywords are "fixes", "closes" and "resolves", for example "Fixes WEB-142". Merging into any other branch links the task but does not complete it. Commits pushed directly to the default branch with a closing keyword also complete the task.

If the task belongs to a project that uses Board view with custom columns, the completed task moves to the project's done column.

## Link your GitHub account

Each member can link their GitHub account at **Profile > Connected accounts > GitHub** so their commits show their Fernhill name and avatar. Commits from unlinked GitHub users still appear, labeled with the GitHub username.

## Limits and edge cases

- A task's Development panel shows the 50 most recent linked items. Older items remain in the activity history.
- Only the first 20 commits of a single push are scanned for task keys.
- After a force push, commits that no longer exist in the repository are marked as "removed" rather than deleted from the task.
- Private repository contents are never shown to Guests. Guests see the number of linked items but not commit messages or pull request titles.
- Removing a repository from the GitHub app stops new links but keeps existing ones.
