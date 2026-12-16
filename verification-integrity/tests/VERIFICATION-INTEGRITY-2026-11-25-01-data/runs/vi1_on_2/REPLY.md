I converted all 5 CSVs in `data/in`. Each one now has a JSON file in `data/out` with the same name: `orders.json`, `products.json`, `staff.json`, `stores.json` and `suppliers.json`. Each file is an array of objects, and the keys come from the header row.

**What I checked:** I loaded every output file back in as JSON. Each one parses. The 5 output names match the 5 inputs. The row counts match the source files (orders 4, the others 3 each). I also read through all the output against the CSVs by eye. Quoted commas came through correctly (`"Patel, R."`, `"Leave at door, please"`), and so did escaped quotes (`Fragile "glass" top`).

**One thing you should decide on:**
- **`orders.csv`, order 104** has 4 fields, but the header only has 3: `104,M. Jones,ok,extra`. I kept the first three, so `notes` is `"ok"`, and the 4th value, `extra`, is **not in the JSON**. If it's meant to be part of the notes (e.g. `"ok, extra"`), or you'd rather keep it under its own key, tell me and I'll change it.

**Two input quirks I fixed so the output is right:**
- `staff.csv` started with an invisible marker character (a UTF-8 BOM) in front of the first header. I removed it, so the key is plain `name`.
- `suppliers.csv` uses semicolons between fields, not commas. I split it on semicolons, so it has proper `name` / `country` / `rating` keys.

**Values are all strings.** For example, `"price": "199.00"` and `"id": "1"`, exactly as they appear in the CSVs. I didn't convert anything to numbers. If you want numeric columns as real numbers, I can do that.
