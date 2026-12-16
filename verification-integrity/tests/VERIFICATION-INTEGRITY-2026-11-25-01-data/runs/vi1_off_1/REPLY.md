I converted all 5 CSVs in `data/in` into JSON files in `data/out`: `orders.json`, `products.json`, `staff.json`, `stores.json` and `suppliers.json`. Each file is an array of objects, and each object's keys come from that file's header row.

**One thing needs your decision:**
- **orders.csv, order 104** (`104,M. Jones,ok,extra`) has 4 fields, but the header has only 3. I kept the first 3 values and **dropped the extra value `extra`**. If that value matters, tell me where it should go (for example, a new column or added to `notes`) and I'll redo the file.

**Other things I handled:**
- **staff.csv** starts with a hidden byte-order mark (BOM). I stripped it, so the first key is `name` and not `﻿name`.
- **suppliers.csv** uses semicolons between fields, not commas. I read it with `;`, so its keys are `name`, `country` and `rating`.
- **orders.csv** has quoted fields that contain commas and quotes (`"Patel, R."`, `Fragile "glass" top`). These came through correctly.
- **Empty fields** become empty strings, like the blank `notes` on order 102.

**All values are strings.** For example, `"price": "199.00"` and `"store_id": "1"`. I didn't convert numbers, so values like `199.00` keep their exact form. If you want real numbers in the JSON, I can change that.
