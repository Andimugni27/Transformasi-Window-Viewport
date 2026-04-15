import matplotlib.pyplot as plt
import matplotlib.animation as animation

def hitung_faktor_skala(w_min, w_max, v_min, v_max):
    """Menghitung nilai Sx dan Sy"""
    sx = (v_max[0] - v_min[0]) / (w_max[0] - w_min[0])
    sy = (v_max[1] - v_min[1]) / (w_max[1] - w_min[1])
    return sx, sy

def transformasi_titik(x_w, y_w, w_min, v_min, sx, sy):
    """Menerapkan rumus transformasi pada satu titik (Xw, Yw) menjadi (Xv, Yv)"""
    x_v = v_min[0] + (x_w - w_min[0]) * sx
    y_v = v_min[1] + (y_w - w_min[1]) * sy
    return x_v, y_v

# 1. Tentukan Batasan Window (World Coordinate)
window_min = (0, 0)
window_max = (100, 100)

# 2. Tentukan Batasan Viewport (Device Coordinate)
viewport_min = (0, 0)
viewport_max = (500, 500)

# 3. Definisikan Objek (Misal: Poligon Segitiga) di dalam Window
objek_x = [20, 80, 50, 20]
objek_y = [20, 20, 80, 20]

# 4. Lakukan Transformasi untuk mendapatkan titik akhir
sx, sy = hitung_faktor_skala(window_min, window_max, viewport_min, viewport_max)

hasil_x = []
hasil_y = []

for i in range(len(objek_x)):
    xv, yv = transformasi_titik(objek_x[i], objek_y[i], window_min, viewport_min, sx, sy)
    hasil_x.append(xv)
    hasil_y.append(yv)

# ================= SETUP VISUALISASI ANIMASI =================
fig, ax = plt.subplots(figsize=(8, 8))

# Gambar kotak batas Window (Garis putus-putus biru)
ax.plot([window_min[0], window_max[0], window_max[0], window_min[0], window_min[0]],
        [window_min[1], window_min[1], window_max[1], window_max[1], window_min[1]],
        'b--', label='Window (World)')

# Gambar kotak batas Viewport (Garis putus-putus merah)
ax.plot([viewport_min[0], viewport_max[0], viewport_max[0], viewport_min[0], viewport_min[0]],
        [viewport_min[1], viewport_min[1], viewport_max[1], viewport_max[1], viewport_min[1]],
        'r--', label='Viewport (Device)')

# Inisialisasi garis objek yang akan dianimasikan
line_objek, = ax.plot([], [], marker='o', color='green', linewidth=2, label='Objek Teranimasi')

# Atur batas area plot agar mencakup kedua koordinat
ax.set_xlim(-50, max(viewport_max[0], window_max[0]) + 50)
ax.set_ylim(-50, max(viewport_max[1], window_max[1]) + 50)
ax.set_title('Animasi Transformasi Window-to-Viewport', fontsize=14)
ax.legend()
ax.grid(True)

# ================= FUNGSI ANIMASI =================
total_frames = 60 # Jumlah frame animasi (semakin besar, semakin lambat/halus)

def init():
    line_objek.set_data([], [])
    return line_objek,

def update(frame):
    # Hitung persentase progres dari 0.0 sampai 1.0
    t = frame / (total_frames - 1)
    
    current_x = []
    current_y = []
    
    # Interpolasi linear: P_sekarang = P_awal + t * (P_akhir - P_awal)
    for i in range(len(objek_x)):
        cx = objek_x[i] + t * (hasil_x[i] - objek_x[i])
        cy = objek_y[i] + t * (hasil_y[i] - objek_y[i])
        current_x.append(cx)
        current_y.append(cy)
        
    line_objek.set_data(current_x, current_y)
    return line_objek,

# Menjalankan animasi
ani = animation.FuncAnimation(
    fig, update, frames=total_frames, init_func=init, 
    blit=True, interval=30, repeat_delay=1000
)

plt.show()