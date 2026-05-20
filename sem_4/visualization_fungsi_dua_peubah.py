import numpy as np
import matplotlib.pyplot as plt

# Resolusi tinggi agar kurva mulus
x = np.linspace(-6, 6, 1000)
y = np.linspace(-6, 6, 1000)
X, Y = np.meshgrid(x, y)

fig, axs = plt.subplots(2, 3, figsize=(16, 10))
axs = axs.flatten()

# --- 1. f(x,y) = sqrt(2y - x^2) / (x^2 + (y-2)^2) ---
# Syarat: y >= x^2/2 dan (x,y) != (0,2)
Z1 = (Y >= X**2 / 2)
axs[0].contourf(X, Y, Z1, levels=[0.5, 1], colors=['#ADD8E6'], alpha=0.6)
axs[0].plot(x, x**2 / 2, 'b-', linewidth=2, label=r'$y = x^2/2$ (Termasuk)')
axs[0].plot(0, 2, 'wo', markeredgecolor='r', markersize=8, label=r'$(0,2)$ Dikecualikan')
axs[0].set_title(r"1. $D_f = \{(x,y) \mid y \geq x^2/2, (x,y) \neq (0,2)\}$")
axs[0].set_ylim(-1, 5)

# --- 2. f(x,y) = sqrt(x / (1-y)) ---
# Syarat: (x >= 0 & y < 1) ATAU (x <= 0 & y > 1)
Z2 = ((X >= 0) & (Y < 1)) | ((X <= 0) & (Y > 1))
axs[1].contourf(X, Y, Z2, levels=[0.5, 1], colors=['#90EE90'], alpha=0.6)
axs[1].axhline(1, color='r', linestyle='--', linewidth=2, label=r'$y=1$ (Tidak termasuk)')
axs[1].plot([0,0], [-6,1], 'b-', linewidth=2, label=r'$x=0$ (Termasuk)')
axs[1].plot([0,0], [1,6], 'b-', linewidth=2)
axs[1].set_title(r"2. $D_f = \{(x,y) \mid (x \geq 0 \wedge y < 1) \vee (x \leq 0 \wedge y > 1)\}$")

# --- 3. f(x,y) = sqrt(y/|x| - 2) ---
# Syarat: y >= 2|x| dan x != 0
Z3 = (Y >= 2 * np.abs(X)) & (X != 0)
axs[2].contourf(X, Y, Z3, levels=[0.5, 1], colors=['#F08080'], alpha=0.6)
axs[2].plot(x[x!=0], 2 * np.abs(x[x!=0]), 'r-', linewidth=2, label=r'$y = 2|x|$')
axs[2].axvline(0, color='w', linestyle='--', linewidth=2, label=r'$x \neq 0$')
axs[2].set_title(r"3. $D_f = \{(x,y) \mid y \geq 2|x|, x \neq 0\}$")
axs[2].set_ylim(-1, 6)

# --- 4. f(x,y) = sqrt(16 - x^2 - y^2) / ln(x+y) ---
# Syarat: x^2+y^2 <= 16, y > -x, y != 1-x
Z4 = (X**2 + Y**2 <= 16) & (Y > -X)
axs[3].contourf(X, Y, Z4, levels=[0.5, 1], colors=['#DDA0DD'], alpha=0.6)
circle = plt.Circle((0, 0), 4, color='purple', fill=False, linewidth=2, label=r'$x^2+y^2=16$')
axs[3].add_patch(circle)
axs[3].plot(x, -x, 'r--', linewidth=2, label=r'$y = -x$ (Tidak termasuk)')
axs[3].plot(x, 1 - x, 'w--', linewidth=2, label=r'$y = 1-x$ (Dikecualikan)')
axs[3].set_title(r"4. $D_f = \{(x,y) \mid x^2+y^2 \leq 16, y > -x, y \neq 1-x\}$")
axs[3].set_xlim(-5, 5); axs[3].set_ylim(-5, 5)

# --- 5. f(x,y) = ln(x - y + 1) / sqrt(y - x + 1) ---
# Syarat: y < x + 1 dan y > x - 1
Z5 = (Y > X - 1) & (Y < X + 1)
axs[4].contourf(X, Y, Z5, levels=[0.5, 1], colors=['#F0E68C'], alpha=0.8)
axs[4].plot(x, x - 1, 'r--', linewidth=2, label=r'$y = x-1$ (Tidak termasuk)')
axs[4].plot(x, x + 1, 'r--', linewidth=2, label=r'$y = x+1$ (Tidak termasuk)')
axs[4].set_title(r"5. $D_f = \{(x,y) \mid x - 1 < y < x + 1\}$")

# --- Styling Tambahan ---
axs[5].axis('off') # Matikan grid yang kosong

for ax in axs[:5]:
    ax.grid(True, linestyle=':', alpha=0.6)
    ax.axhline(0, color='k', linewidth=0.8)
    ax.axvline(0, color='k', linewidth=0.8)
    ax.set_aspect('equal', adjustable='datalim') # Proporsi sumbu x dan y setara
    ax.legend(loc='upper right', fontsize='small')

plt.tight_layout()
plt.show()