Glad the homepage is faster. But I wouldn't switch CDNs. The fact that it's slow only when you're logged in points away from the CDN and toward your server. My first answer was about front-end speed (images, files). This is a different problem, and those fixes won't touch it.

**Why the CDN isn't the cause**

- Cloudflare mostly speeds up static files like images, CSS and JavaScript. Those load the same whether you're logged in or not.
- Search results are built fresh for each search, so a CDN usually can't cache them anyway.
- Pages for logged-in users are almost always sent straight to your server, skipping the cache. That's normal, and it would happen on any CDN or any paid plan.

So for logged-in users, Cloudflare mostly passes the search request through to your server, and your server is taking about 8 seconds to answer.

**What usually causes "slow only when logged in"**

- **Extra work done for logged-in users.** For example, the site looks up your order history, wishlist, member pricing or saved preferences for every result.
- **A slow database query** that only runs when the site knows who you are.
- **A plugin or add-on** that only switches on for logged-in users. Admin toolbars, analytics, membership plugins and page builders are common culprits.
- **Admin accounts in particular.** If you're testing while logged in as the site owner, you may be loading extra admin tools that customers never see.

**How to narrow it down (about 15 minutes)**

1. **Find out if the delay is the server.** In Chrome, open the search page, press F12 and go to the **Network** tab. Reload the page and click the first item in the list, which is the page itself. Under **Timing**, look at "Waiting for server response." If that's around 7–8 seconds, the server is the bottleneck. That confirms it isn't images or the CDN.
2. **Test with a regular customer account**, not your admin account. If that's fast, the slowdown comes from admin-only features, and your customers may not be affected the way you are.
3. **Check whether customers are actually hitting it.** Are the complaints coming from logged-in customers on the search page? That tells you how urgent this is.
4. **Turn off plugins one at a time** (on a staging copy if you have one) and re-test the logged-in search. If one of them is the cause, it'll show up quickly.

**What platform is your site on?** WordPress/WooCommerce, Shopify, Squarespace, or something custom? The next step depends a lot on that. On WordPress, for example, a free plugin called Query Monitor will show you exactly which database query or plugin is slow on that page. On Shopify, it's more likely an installed app. Tell me the platform and what step 1 shows, and I can get much more specific.
