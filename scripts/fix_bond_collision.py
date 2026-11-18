import os

STUDIO_PATH = os.path.join("sage-web", "src", "components", "GlobalScaleSyndicateStudio.tsx")

with open(STUDIO_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. State definition in Tab 93
target_state = "  const [bondTranches, setBondTranches] = useState<BondTranche[]>([]);"
replace_state = "  const [interplanetaryBondTranches, setInterplanetaryBondTranches] = useState<BondTranche[]>([]);"

# 2. Fetch in fetchPanopticon
target_fetch = """      if (bondTrnRes && bondTrnRes.ok) {
        const data: BondTranche[] = await bondTrnRes.json();
        setBondTranches(data);
      }"""
replace_fetch = """      if (bondTrnRes && bondTrnRes.ok) {
        const data: BondTranche[] = await bondTrnRes.json();
        setInterplanetaryBondTranches(data);
      }"""

# 3. Tab 93 table
target_table_count = "{bondTranches.length} Active Debt Tranches"
replace_table_count = "{interplanetaryBondTranches.length} Active Debt Tranches"

target_table_map = "{bondTranches.map((t) => ("
replace_table_map = "{interplanetaryBondTranches.map((t) => ("

assert target_state in content, "target_state not found"
assert target_fetch in content, "target_fetch not found"
assert target_table_count in content, "target_table_count not found"
assert target_table_map in content, "target_table_map not found"

content = content.replace(target_state, replace_state, 1)
content = content.replace(target_fetch, replace_fetch, 1)
content = content.replace(target_table_count, replace_table_count, 1)
content = content.replace(target_table_map, replace_table_map, 1)

with open(STUDIO_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("Fixed bondTranches collision in GlobalScaleSyndicateStudio.tsx successfully!")
