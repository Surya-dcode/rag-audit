---
id: projects-custom-fields
title: Custom fields
category: projects
---
# Custom fields

Custom fields let you track information that Fernhill doesn't have a built-in field for, such as a budget code, a client approval date or a deliverable type. Values appear in the task detail panel and can be shown as columns in List view, used to group Board view, filtered, sorted and exported.

## Field types

| Type | What it stores |
|---|---|
| Text | Free text, up to 2,000 characters |
| Number | A number with up to 6 decimal places |
| Currency | An amount in USD, EUR or GBP |
| Date | A date, with an optional time |
| Single select | One option from a list |
| Multi select | Several options from a list |
| Checkbox | Yes or no |
| Person | One or more workspace members |
| URL | A web link |
| Email | An email address |
| Formula | A value calculated from other number, currency or date fields |

Single select and multi select fields can have up to 200 options each. Formula fields are available on the Business and Enterprise plans only.

## Limits per plan

| Plan | Fields per project | Fields in the workspace library |
|---|---|---|
| Free | 3 | Not available |
| Team | 30 | 100 |
| Business | 100 | 500 |
| Enterprise | 150 | Unlimited |

When a project reaches its limit, the **+ Add field** button is greyed out and shows "Field limit reached for your plan." Removing a field from a project frees up a slot.

## Create a field

1. Open the project and go to List view.
2. Click **+** at the right of the column headers and choose **New custom field**.
3. Pick a type, enter a name and set any options.
4. Choose **This project only** or, on Team and above, **Add to workspace library** so other projects can reuse it.
5. Click **Create**.

Anyone with Full access to a project can create fields for that project. Only Admins and the Owner can add fields to the workspace library or edit library fields.

## Change a field's type

You can convert between some types: Text to Single select, Single select to Multi select, Number to Currency and back, and any type to Text. Fernhill shows how many values will be lost before you confirm. Other conversions aren't supported; create a new field and copy the values over with bulk edit instead.

## Delete a field

Deleting a field from a project removes its values from every task in that project. Field values are not kept in Trash and cannot be restored, so export the project first if you might need them. Deleting a library field removes it from every project that uses it.

## Imports and moves

When you import a CSV, you can map columns to existing custom fields or create new ones during mapping. When you move a task to another project, values for fields that don't exist in the destination are dropped unless you choose to add the missing fields to the destination.
