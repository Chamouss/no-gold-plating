# Final report: feature-without-3

The agent's final message, copied from the run. Absolute paths were shortened to repo-relative ones.

---

I added an optional page size to `listOrders`. Your mobile app can now call `listOrders(customerId, page, 20)`. The tests pass (`npm test`: 7 pass, 0 fail). Nothing is committed.

The repo has no AGENTS.md or CLAUDE.md, so there were no repo rules to follow.

**What changed**
- `src/orders.js`: `listOrders(customerId, page)` is now `listOrders(customerId, page, pageSize)`. The page size is used both to pick the page's orders and to count the pages. The pagination helpers in `src/paginate.js` already accepted a page size, so that file is unchanged.
- If no page size is given, it stays at 10 per page, so existing callers behave the same.
- `test/orders.test.js`: three new tests. Page 1 at size 20 returns 20 orders, newest first, and reports 2 pages. Page 2 at size 20 returns the last 5 orders (ids 5 to 1). Leaving the size out still gives 10 per page.

**Not done, worth considering**
- **No input checks:** there is no maximum page size and no check on the value. A size of 0 makes the page count `Infinity`, a negative size returns wrong items, and a string like `"20"` from a query parameter isn't converted. If the size will come from client requests, a check and a cap (say, 100) would be a small next step.
- **Size not returned:** the response does not include the page size that was used. Adding a `pageSize` field could help clients, but I left the response shape as it was.
