# Lab 09 · How noisy is POMM?
# Run from the Lab09 folder:  python pomm_noise.py
# Write each step under its comment. Run after every step.

# ---------------------------------------------------------------- In class

# Step 1. Import NumPy and Matplotlib. Read columns 2, 8 and 10 with np.loadtxt.
#         Print the shape and the first three rows.
import numpy as np
#import matplotlib as plt
import matplotlib.pyplot as plt

data = np.loadtxt("POMM.NA.tenv3", usecols=(2, 8, 10), skiprows=1)
print(data, "shape:", data.shape, data[:3])


# Step 2. Make year, east_mm and north_mm from the three columns.
east_m = data[:, 1]
north_m = data[:, 2]
east_mm = 1000*east_m
north_mm = 1000*north_m
year = data[:, 0]
print(year, east_mm, north_mm)

# Step 3. Keep the days before the earthquake (year < 2004.742).
mask = year < 2004.742
#         Make t and east. Print how many days, and the first and last year.
t = year[mask]
east = east_mm[mask]
print("first and last year", t[0], t[-1])
# Step 4. Plot east against t. Save results/east_raw.png.

eastmap = plt.plot(east, t, ".", markersize =2)

plt.xlabel("East position (mm)")
plt.ylabel("Time")
plt.title("POMM East position change in time graph")
plt.savefig("results/eastmap.png")
plt.close()


# Step 5. Fit a straight line with np.polyfit. Print slope and intercept.
slope, intercept = np.polyfit(t, east, 1)
print("Slope:", slope)
print("Intercept (mm):", intercept)


print("first and last year", t[0], t[-1])
# Step 6. Make trend and residual. Plot the residual. Save results/east_residual.png.
trend = slope * t + intercept
residual = east - trend
print("t shape: ", t.shape)
print(t)
print("first and last year", t[0], t[-1])
plt.plot(t, residual, ".", markersize =2)
plt.savefig("results/residualplot.png")


# Step 7. Print the standard deviation of east and of residual.
print("std of raw east:", np.std(east))
print("std of detrended east", np.std(residual))

# Step 8. Add assert checks for the slope and the residual standard deviation.


# ---------------------------------------------------------------- Homework

# H1. Write detrend(t, x) and test it on hand-worked examples.


# H2. Detrend the North component with your function. Save results/north_residual.png.


# H3. Divide the Lab 07 offsets by your standard deviations.


# H4. Read data/CRBT.NA.tenv3 and keep the days from 2005.0 onward. Detrend east and north
#     with your function. Plot both residuals. Save results/crbt_residual.png.
