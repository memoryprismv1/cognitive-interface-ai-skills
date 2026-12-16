Good news on the homepage. I don't think a different CDN or a paid Cloudflare plan will fix the search page, though.

The detail that it's only slow when you're logged in matters a lot. My first advice assumed the problem was heavy files: images, scripts and so on. Those files are the same whether you're logged in or not, so they can't explain this. Something is happening on your server that only happens for logged-in users.

**Why the CDN can't help here:** CDNs generally don't cache pages for logged-in users, because those pages can be personal to each visitor (your account, your cart). When you're logged in, every search request goes straight to your server, and the server is taking about 8 seconds to build the page. Logged out, you probably get a fast cached copy or a simpler page. That's normal CDN behaviour, so changing CDN wouldn't change it.

**What I'd check next:**

1. **Find out where the time goes.** While logged in, open the search page in Chrome, press F12, go to the Network tab and reload. Click the first item, which is the page itself, and look at "Waiting for server response" (also called TTFB). If most of the 8 seconds is there, the server is the bottleneck. Do the same logged out to compare.
2. **Check whether your account is an admin account.** If it is, the slowness may only affect you. Admin toolbars, editing tools and debugging plugins often load extra data on every page. Try a normal customer account, or create a test one. If that's fast, your customers may never see the problem.
3. **Look at anything that personalises search results.** Examples are customer-specific prices, wishlists, "recently viewed", stock checks or recommendations. Any of these can make the server run extra database lookups for every result. One badly written plugin or feature can easily add several seconds.
4. **Turn off plugins one at a time, if your platform uses them.** Do it on a staging copy if you can, and re-test the logged-in search after each one.

What is the site built on (WordPress/WooCommerce, Shopify, Squarespace, custom)? Once I know, I can point you to the likely cause and the specific tools for checking it.

The new information that the slowness only happens when you're logged in shifted my diagnosis from front-end files to server-side processing for logged-in users. That rules out the CDN as the fix. **[Context Course Correction used]**
