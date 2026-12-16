I converted all 5 CSVs in `data/in` to JSON files in `data/out`: `orders.json`, `products.json`, `staff.json`, `stores.json` and `suppliers.json`. Each file is an array of objects keyed by the header row. There's one data problem you should look at: row 104 in `orders.csv`.

**Row 104 has an extra field.** `104,M. Jones,ok,extra` has 4 values but the header only has 3. I didn't want to drop data without telling you, so I kept the 3 normal keys and put the leftover value in an `"_extra": ["extra"]` key on that object. If that last value belongs in `notes` (for example, an unquoted comma), or should just be dropped, tell me and I'll change it.

Three other files needed small fixes to convert correctly:
- **`suppliers.csv` uses semicolons, not commas.** I split it on `;` so you get proper `name`, `country` and `rating` keys.
- **`staff.csv` starts with an invisible byte-order mark.** I removed it so the first key is `name` and not `﻿name`.
- **`orders.csv` has quoted fields.** Values with commas inside them (`"Patel, R."`) and escaped quotes (`Fragile "glass" top`) came through correctly.

All values are strings, exactly as they appear in the CSVs: `"price": "199.00"`, not `199`. I did this so nothing gets changed, like `199.00` turning into `199`. If you'd rather have numbers converted to JSON numbers, I can do that. Empty cells (like the `notes` for order 102) are empty strings.
