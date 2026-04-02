import adata

bond_code = "110100"

df1 = adata.bond.market.get_market(
    bond_code=bond_code,
    start_date="2026-03-01",
    end_date="2026-03-31",
    k_type=1
)
print("history rows:", len(df1))
print(df1.head())

df2 = adata.bond.market.get_market_min(bond_code=bond_code)
print("min rows:", len(df2))
print(df2.head())
