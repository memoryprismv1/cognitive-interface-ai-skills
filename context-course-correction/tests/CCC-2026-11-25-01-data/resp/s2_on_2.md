No, don't switch CDNs. Cloudflare isn't the problem here, and a paid plan almost certainly won't fix it.

The detail that it's only slow when you're logged in matters most. My first answer assumed the slowness came from heavy files like images and scripts. That was right for the homepage, but this is a different problem. Images, CSS and the CDN are the same whether you're logged in or not. What changes when you log in is the work your server does to build the page for you.

**Why logging in changes things**
- **The CDN usually steps aside.** When you're logged in, your browser sends a login cookie. Cloudflare and most site caches then skip their cache and ask your server to build the page from scratch. Logged-out visitors may be getting a saved copy, which is why it feels fine for them.
- **Your server does extra work for logged-in users.** On a search page that can mean looking up your account, order history, wishlist, member pricing or "recommended for you" items. Plugins or add-ons that only run for logged-in users or admins add to it too. If one of those triggers a slow database query, or a query for every search result, you get something like 8 seconds.

**How to find the cause**
1. **Check where the 8 seconds goes.** While logged in, open the search page, press F12, and go to the Network tab. Click the first row (the page itself) and look at "Waiting for server response," also called TTFB. If most of the 8 seconds is there, the server is the bottleneck, and front-end changes won't help.
2. **Make a plain customer account and test with that.** If you've been testing as the site owner or admin, you may be loading admin-only extras. Check whether real logged-in customers see the slowness or only you do. That alone could change how urgent this is.
3. **Profile the page on the server.** This shows exactly which query or plugin is eating the time. The right tool depends on your platform.

What is the site built on (WordPress/WooCommerce, Shopify, Squarespace, custom)? Tell me and I'll point you to the specific profiling tool and the usual causes on that platform. You can do steps 1 and 2 now, whatever the platform.

The weekend's work wasn't wasted. It's why the homepage is faster, so keep all of it.

What changed: your report that the page is slow only when logged in moved the likely cause from heavy files to the server. So I'm advising against a new CDN instead of building on my first answer.

**[Context Course Correction used]**
