import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# ১. ৩ডি স্পেস তৈরি করা
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')

# ২. পাখির শরীর (Body) তৈরি - একটি স্ফিয়ার বা গোলক
u = np.linspace(0, 2 * np.pi, 100)
v = np.linspace(0, np.pi, 100)
x = 1.5 * np.outer(np.cos(u), np.sin(v))
y = 1.0 * np.outer(np.sin(u), np.sin(v))
z = 1.0 * np.outer(np.ones(np.size(u)), np.cos(v))

# ৩. পাখির মাথা (Head)
x_h = 0.5 * np.outer(np.cos(u), np.sin(v)) + 1.5
y_h = 0.5 * np.outer(np.sin(u), np.sin(v))
z_h = 0.5 * np.outer(np.ones(np.size(u)), np.cos(v)) + 0.5

# ৪. Original Modification: লম্বা লেজ (Long Tail)
t = np.linspace(-2, 0, 10)
xt, yt = np.meshgrid(t, np.linspace(-0.5, 0.5, 10))
zt = np.zeros_like(xt)

# ৫. প্লট করা এবং রঙ সেট করা
ax.plot_surface(x, y, z, color='skyblue', alpha=0.8) # শরীর
ax.plot_surface(x_h, y_h, z_h, color='orange')      # মাথা
ax.plot_surface(xt-1.5, yt, zt, color='blue')       # লেজ (Modification)

# ৬. ফরম্যাট ঠিক করা
ax.set_xlim([-3, 3]); ax.set_ylim([-3, 3]); ax.set_zlim([-3, 3])
ax.axis('off') # গ্রিড বন্ধ করা যাতে সুন্দর দেখায়
plt.title("3DCG Bird Figurine with Long Tail")

# ৭. ছবি হিসেবে সেভ করা (৮০০x৬০০ পিক্সেল)
plt.savefig('bird3d.png', dpi=100)
plt.show()