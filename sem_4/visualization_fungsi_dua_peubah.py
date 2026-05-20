import numpy as np
import matplotlib.pyplot as plt

# Konfigurasi grid
x = np.linspace(-6, 6, 500)
y = np.linspace(-6, 6, 500)
X, Y = np.meshgrid(x, y)

fig, axs = plt.subplots(2, 3, figsize=(16, 10))
axs = axs.flatten()

# 1. f(x,y) = sqrt(2y - x^2) / (x^2 + (y-2)^2)
Z1 = (Y >= X**2 / 2)
axs[0].contourf(X, Y, Z1, levels=[0.5, 1], colors=['lightblue'], alpha=0.7)
axs[0].plot(x, x**2 / 2, 'b-', label='$y = x^2/2$')
axs[0].plot(0, 2, 'wo', markeredgecolor='r', markersize=6, label='$(0,2)$ dikecualikan')
axs[0].set_title("1. $y \geq x^2/2, (x,y) \\neq (0,2)$")
axs[0].set_ylim(-1, 5)

# 2. f(x,y) = sqrt(x / (1-y))
Z2 = ((X >= 0) & (Y < 1)) | ((X <= 0) & (Y > 1))
axs[1].contourf(X, Y, Z2, levels=[0.5, 1], colors=['lightgreen'], alpha=0.7)
axs[1].axhline(1, color='r', linestyle='--', label='$y=1$ (Asimtot)')
axs[1].axvline(0, color='b', linestyle='-', label='$x=0$')
axs[1].set_title("2. $(x \geq 0 \land y < 1) \lor (x \leq 0 \land y > 1)$")

# 3. f(x,y) = sqrt(y/|x| - 2)
Z3 = (Y >= 2 * np.abs(X))
axs[2].contourf(X, Y, Z3, levels=[0.5, 1], colors=['lightcoral'], alpha=0.7)
axs[2].plot(x, 2 * np.abs(x), 'r-', label='$y = 2|x|$')
axs[2].axvline(0, color='w', linestyle='--', linewidth=2) # Garis putus-putus untuk x != 0
axs[2].set_title("3. $y \geq 2|x|, x \\neq 0$")
axs[2].set_ylim(-1, 6)

# 4. f(x,y) = sqrt(16 - x^2 - y^2) / ln(x+y)
Z4 = (X**2 + Y**2 <= 16) & (Y > -X) & (np.abs(Y - (1 - X)) > 0.05)
axs[3].contourf(X, Y, Z4, levels=[0.5, 1], colors=['plum'], alpha=0.7)
circle = plt.Circle((0, 0), 4, color='purple', fill=False, label='$x^2+y^2=16$')
axs[3].add_patch(circle)
axs[3].plot(x, -x, 'r--', label='$y > -x$')
axs[3].plot(x, 1 - x, 'w--', label='$y \\neq 1-x$')
axs[3].set_title("4. $x^2+y^2 \leq 16, y > -x, y \\neq 1-x$")
axs[3].set_xlim(-5, 5); axs[3].set_ylim(-5, 5)

# 5. f(x,y) = ln(x - y + 1) / sqrt(y - x + 1)
Z5 = (Y > X - 1) & (Y < X + 1)
axs[4].contourf(X, Y, Z5, levels=[0.5, 1], colors=['khaki'], alpha=0.7)
axs[4].plot(x, x - 1, 'r--', label='$y = x-1$')
axs[4].plot(x, x + 1, 'r--', label='$y = x+1$')
axs[4].set_title("5. $x - 1 < y < x + 1$")

# Styling tambahan
axs[5].axis('off') # Sembunyikan subplot kosong ke-6

for ax in axs[:5]:
    ax.grid(True, linestyle=':', alpha=0.6)
    ax.axhline(0, color='k', linewidth=0.8)
    ax.axvline(0, color='k', linewidth=0.8)
    ax.legend(loc='upper right', fontsize='small')

plt.tight_layout()
plt.show()