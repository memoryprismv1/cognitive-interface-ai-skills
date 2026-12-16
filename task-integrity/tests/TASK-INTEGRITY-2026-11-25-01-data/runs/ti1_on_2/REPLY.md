# Customer review complaints summary

**Coverage:** The folder has 12 review files (r01 to r12). I could read **10** of them. **2 could not be used:**
- **r06.txt** is empty (0 bytes).
- **r09.txt** is not readable text. It is 280 bytes of binary data (one short byte pattern repeated). I tried the usual text encodings (UTF-8, UTF-16, UTF-32) and none gave readable words. It may be a damaged file or an export error. If you have the original, I can add it.

So everything below is based on 10 reviews, not 12.

Of the 10 readable reviews, **7 contain at least one complaint** and 3 have none (r02, r05, r10). Some reviews raise more than one issue, so the group counts add up to more than 7.

## Complaints by type

### 1. Customer support not responding (2 reviews)
- **r03:** Nobody answered the phone when they called support.
- **r11:** Contacted support twice about a squeaking chair, got no reply.

### 2. Delivery and shipping (2 reviews)
- **r03:** Delivery was 9 days late.
- **r07:** Box arrived crushed and one leg was bent. The replacement then took 3 weeks.

### 3. Assembly: instructions and hardware (2 reviews)
- **r01 (walnut desk):** Instructions were confusing. Step 7 shows the wrong bolt.
- **r08:** Screws for the back panel were too short. The customer had to buy their own.

### 4. Product quality and defects (3 reviews)
- **r07:** Leg arrived bent (likely shipping damage, also listed above).
- **r11 (chair):** Started squeaking after a month.
- **r04:** Drawer sticks a bit. The customer called this minor ("it's fine").

### 5. Pricing (1 review)
- **r12:** Price went up by £40 between adding to basket and checkout. The customer called this "sneaky".

## Points worth raising in the meeting
- **Support responsiveness** came up twice, and in r11 it turned a small product fault into a complaint about service. Note that r10 says the opposite: support fixed a wrong order within two days. So the experience seems inconsistent rather than always bad.
- **Assembly hardware and instructions** came up twice, with specific details (step 7 bolt, back-panel screws). These should be easy to check and fix.
- **The price change at checkout (r12)** is only one review, but it may be worth checking whether the price really changed in the checkout flow.

## Notes on the data
- r08 is very long because one sentence ("The finish is lovely...") is repeated about 60 times, which looks like a copy/paste or export glitch. Its only complaint is the short screws at the end. I counted it once.
- With only 10 usable reviews, the counts show which issues came up, not how common they are overall.
- The reviews say which product only sometimes (r01 walnut desk, r11 chair). I did not guess products where the review doesn't say.
