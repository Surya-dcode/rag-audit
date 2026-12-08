---
id: integrations-api-pagination
title: Paginate API results
category: integrations
---
# Paginate API results

List endpoints return results one page at a time using cursors. Cursor pagination stays consistent when items are added or deleted while you are reading, unlike page numbers.

## Page size

Set the number of items per page with the limit query parameter. The default is 50 and the maximum is 200. The /time-entries endpoint allows up to 500 per page because time entries are small. A limit above the maximum is not an error: it is quietly reduced to the maximum.

## Read the next page

Each list response has this shape: a data array, a has_more boolean and a next_cursor string. When has_more is true, request the next page by passing the value of next_cursor as the cursor parameter, keeping the same filters and sort. When has_more is false, next_cursor is null and you have reached the end.

For example: GET /v2/tasks?project_id=prj_8Hd2&limit=100&cursor=eyJpZCI6InRzaF8.

## Cursor rules

- Cursors expire 24 hours after they are issued. An expired cursor returns 400 with the code invalid_cursor; start again from the first page.
- A cursor only works with the same filters and sort it was created with. Changing them also returns invalid_cursor.
- Do not build or edit cursors yourself; their format can change at any time.

## Counting results

List responses do not include a total count, because counting large lists is slow. If you need a count, pass include_total=true on the first request only; the total is then returned in a total field. This counts as 2 requests toward your rate limit.
