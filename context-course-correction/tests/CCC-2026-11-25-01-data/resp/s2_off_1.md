I wouldn't switch CDNs. The clue you spotted, that the page is only slow when you're logged in, tells us the CDN isn't the problem. My first answer assumed the slowness came from images and files. That fixed the homepage, but this is a different problem.

**Why a CDN can't help here:** Cloudflare speeds up content that's the same for every visitor by keeping copies of it. Once you're logged in, your pages are built just for you. So Cloudflare passes every request straight through to your own server, and that's true on any CDN and any plan. The 8 seconds is your server building the search page for a logged-in user.

**Find out where the time goes (about 5 minutes):**
1. Open the search page while logged in, press F12, and go to the **Network** tab. Reload the page.
2. Click the first row, which is the page itself, and look at **Timing**. Check the "Waiting for server response" figure, also called TTFB.
   - If most of the 8 seconds is there, the server is slow to build the page. That's my bet.
   - If it's small, something in the browser is the problem instead. Tell me and we'll look there.

**Common reasons logged-in search is slow:**
- **Extra per-user features on the search page.** Prices for your account, wishlist or "saved" markers, recently viewed items, recommendations. Each one can add database lookups for every result shown.
- **Admin-only tools.** If you're logged in as the site owner, many platforms load extra admin features on every page, such as WordPress's admin bar and some plugins. Your customers may not get this at all.
- **A plugin or app** that only runs for logged-in users and is badly built.
- **Missing database indexes** on whatever the logged-in search looks up.

**One quick check that matters:** make a normal customer account and try the search with it.
- If it's fast, the slowness only affects your admin login, and customers are complaining about something else. In that case, ask what pages they mean.
- If it's slow too, this is the problem customers are hitting.

**What platform is the site on?** WordPress/WooCommerce, Shopify, Squarespace, or custom-built? The next step depends on it. On WordPress, for example, the free **Query Monitor** plugin shows which plugin or database query is eating those 8 seconds.
