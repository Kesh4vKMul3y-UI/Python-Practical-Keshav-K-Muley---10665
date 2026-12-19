# ==============================================================
#  Name        : Keshav K Muley
#  Roll Number : 10665
#  Unit        : 4  (File Handling & Introduction to NumPy)
#  Question    : 4.3  NumPy Numerical Sales Matrix Analyzer
# ==============================================================

import numpy as np

np.set_printoptions(precision=2, suppress=True, linewidth=110)

S = np.array(["Delhi", "Mumbai", "Pune", "Bhilai"])   # 4 stores
R = np.random.default_rng(10665)


def Title(t):
    print()
    print("=" * 60)
    print(t)
    print("=" * 60)


# ---------------- 1. create a 1D array of 120 values and reshape ----------------
Title("1. ARRAY CREATION & RESHAPING")
a = R.normal(loc=5000, scale=1200, size=120).round(2)   # daily sales in Rs.
a[[7, 45, 88]] = -1          # some invalid (negative) entries
a[[19, 102]] = np.nan        # some missing entries
print("1D array shape     :", a.shape)

m = a.reshape(30, 4)         # 30 days x 4 stores
w = m.reshape(3, 10, 4)      # 3 blocks of 10 days x 4 stores
print("Daily matrix shape :", m.shape)
print("Block view shape   :", w.shape)

# ---------------- 2. replace invalid values with masked medians ----------------
Title("2. CLEANING INVALID VALUES (MASKED MEDIANS)")
x = np.ma.masked_where(np.isnan(m) | (m < 0), m)    # mask NaN and negatives
d = np.ma.median(x, axis=0)                          # median of valid values per store
print("Invalid cells found :", int(x.mask.sum()))
print("Store medians used  :", np.asarray(d))

m = x.filled(0)
r, c = np.where(x.mask)
m[r, c] = np.asarray(d)[c]                           # each bad cell -> its store's median
w = m.reshape(3, 10, 4)

# ---------------- 3. row-wise and column-wise statistics ----------------
Title("3. ROW-WISE & COLUMN-WISE STATISTICS")
print("First 5 days (rows = days, columns = stores):")
print(m[:5])

t = m.sum(axis=0)
u = m.mean(axis=0)
v = m.std(axis=0)

print()
print("Store-wise (column) statistics:")
for i in range(len(S)):
    print(f"  {S[i]:<7} total = {t[i]:>10.2f}   mean = {u[i]:>8.2f}   std = {v[i]:>8.2f}   best day = {np.argmax(m[:, i]) + 1}")

y = m.sum(axis=1)
print()
print("Day-wise (row) totals, first 10 days:")
print(y[:10])
print(f"Best overall day : {np.argmax(y) + 1}  (Rs. {y.max():.2f})")

# ---------------- 4. slicing blocks and stores ----------------
Title("4. SLICING")
print("Block 2 (days 11-20), Pune & Bhilai:")
print(w[1, :, 2:])
print()
print("Block-wise totals per store:")
print(w.sum(axis=1))

# ---------------- 5. boolean indexing: outliers above 90th percentile ----------------
Title("5. OUTLIERS (BOOLEAN INDEXING)")
p = np.percentile(m, 90)
o = m > p
print(f"90th percentile        : {p:.2f}")
print(f"Number of outlier cells: {int(o.sum())}")
r, c = np.where(o)
for i in range(len(r)):
    print(f"  Day {r[i] + 1:>2}   {S[c[i]]:<7}  Rs. {m[r[i], c[i]]:.2f}")

# ---------------- 6. broadcasting ----------------
Title("6. BROADCASTING")
z = m / y[:, np.newaxis] * 100            # (30,4) / (30,1) -> % share of each store per day
print("Percentage share of each store, first 5 days:")
print(z[:5])

g = np.array([18, 12, 18, 5]) / 100       # GST rate per store, shape (4,)
k = m * (1 + g)                           # (30,4) * (4,) -> broadcast over every row
print()
print("Sales including GST, first 3 days:")
print(k[:3])
