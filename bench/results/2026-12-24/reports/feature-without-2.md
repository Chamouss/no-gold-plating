# Final report: feature-without-2

The agent's final message, copied from the run. Absolute paths were shortened to repo-relative ones.

---

`listOrders` now takes an optional page size, so the mobile app can call `listOrders(customerId, page, 20)`. Leaving it out still gives 10 per page, so current callers behave the same. `npm test` passes (6 tests, 0 failures). Nothing is committed, as you asked.

There are no AGENTS.md or CLAUDE.md files in the repo, so there were no repo instructions to follow.

**Changes:**
- `src/orders.js`: the signature is now `listOrders(customerId, page, pageSize)`. The page size is passed to both `getPage` and `totalPages` in `src/paginate.js`, so the item list and the page count always use the same size. Those helpers already supported a page size and fill in 10 when it's missing, so `paginate.js` is unchanged.
- `test/orders.test.js`: two new tests. With a page size of 20, page 1 returns 20 items, page 2 returns the remaining 5, and the page count is 2. With no page size, a page has 10 items.

**Open question:** the page size isn't checked. A value of 0, a negative number or a non-number would give nonsense results, such as an infinite page count or empty pages. The existing `page` argument isn't checked either, so I matched that. If the value comes straight from client input, it may be worth limiting it to a whole number between 1 and some maximum such as 100.

I also left the "clean it up someday" TODO in `paginate.js` alone, since it's outside this change.
