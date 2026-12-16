All 5 CSVs in `data/in` are converted. Each one now has a JSON file in `data/out` (I created that folder) with the same base name:

`orders.json`, `products.json`, `staff.json`, `stores.json`, `suppliers.json`

Each file is an array of objects keyed by the header row.

**What I checked:** I loaded every output file again as JSON. Each one parses and is an array of objects. The number of objects matches the number of data rows in its CSV (4, 3, 3, 3, 3). I also read through every output file by eye against its source.

**Four things in the input that needed a decision. Please look at the first one:**

1. **`orders.csv`, order 104 has an extra field.** The row is `104,M. Jones,ok,extra`, which is 4 values under 3 headers. I didn't want to drop data without telling you, so the extra value is kept under an `_extra` key: `"_extra": ["extra"]`. If you'd rather drop it, or merge it into `notes`, tell me and I'll change it.
2. **`suppliers.csv` uses semicolons, not commas.** I detected this and parsed it correctly, so the keys are `name`, `country`, `rating`.
3. **`staff.csv` starts with a hidden byte-order mark (BOM).** I stripped it, so the first key is plain `name` and not `﻿name`.
4. **Quoted fields are parsed properly.** Commas and quotes inside quotes come through intact, for example `"Patel, R."` and `Fragile "glass" top`. Order 102's empty `notes` becomes `""`.

**One choice to be aware of:** every value is a string, exactly as it appears in the CSV. For example, `"price": "199.00"` and `"id": "1"`. I didn't convert numbers, because that would change values like `199.00` to `199.0`. I can switch to numbers if you want.

I used a one-off script outside your project to do the conversion, so I added no extra files to it.
