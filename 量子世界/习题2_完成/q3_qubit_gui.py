import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from qutip import basis, sigmax, sigmay, sigmaz, expect, Qobj, Bloch

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def rot_gate(op, deg):
    rad = np.radians(deg)
    return (-1j * rad / 2 * op).expm()


class QubitGateApp:
    def __init__(self, root):
        self.root = root
        self.root.title("单量子比特门交互操作界面")
        self.root.geometry("1080x650")
        self.root.minsize(940, 560)
        self.root.configure(bg="#f5f5f5")

        self.state = basis(2, 0)
        self.history = []

        self.gates = {
            "X": sigmax(),
            "Y": sigmay(),
            "Z": sigmaz(),
            "H": (sigmax() + sigmaz()) / np.sqrt(2),
            "S": Qobj([[1, 0], [0, 1j]]),
            "T": Qobj([[1, 0], [0, np.exp(1j * np.pi / 4)]]),
        }

        self._build_ui()
        self.update_display()

    def _build_ui(self):
        main_frame = ttk.Frame(self.root, padding=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        main_frame.columnconfigure(0, weight=1, minsize=540)
        main_frame.columnconfigure(1, weight=0, minsize=400)
        main_frame.rowconfigure(0, weight=1)

        left_frame = ttk.Frame(main_frame)
        left_frame.grid(row=0, column=0, sticky="nsew")

        self.fig = plt.Figure(figsize=(5.4, 5.4), dpi=100)
        self.ax = self.fig.add_subplot(111, projection="3d")
        self.canvas = FigureCanvasTkAgg(self.fig, master=left_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        right_frame = ttk.Frame(main_frame, padding=(12, 4, 4, 4))
        right_frame.grid(row=0, column=1, sticky="nsew")

        ttk.Label(right_frame, text="单量子比特操控面板", font=("Microsoft YaHei", 12, "bold")).pack(anchor="w", pady=(0, 8))

        self.reset_btn = ttk.Button(right_frame, text="初始化：重置为 |0⟩", command=self.reset_state)
        self.reset_btn.pack(fill=tk.X, pady=(0, 10))

        std_box = ttk.LabelFrame(right_frame, text="常用单比特门", padding=8)
        std_box.pack(fill=tk.X, pady=(0, 10))

        self.std_buttons = {}
        names = ["X", "Y", "Z", "H", "S", "T"]
        for idx, g in enumerate(names):
            btn = ttk.Button(std_box, text=g, width=8, command=lambda name=g: self.apply_std_gate(name))
            btn.grid(row=idx // 3, column=idx % 3, padx=4, pady=4, sticky="ew")
            self.std_buttons[g] = btn
        for c in range(3):
            std_box.columnconfigure(c, weight=1)

        rot_box = ttk.LabelFrame(right_frame, text="自定义旋转门", padding=8)
        rot_box.pack(fill=tk.X, pady=(0, 10))

        angle_row = ttk.Frame(rot_box)
        angle_row.pack(fill=tk.X, pady=(0, 6))
        ttk.Label(angle_row, text="旋转角度 (°):").pack(side=tk.LEFT)
        self.angle_var = tk.StringVar(value="90")
        self.angle_entry = ttk.Entry(angle_row, textvariable=self.angle_var, width=10)
        self.angle_entry.pack(side=tk.LEFT, padx=6)

        rot_btn_row = ttk.Frame(rot_box)
        rot_btn_row.pack(fill=tk.X)
        self.rot_buttons = {}
        for axis, op in [("Rx", sigmax()), ("Ry", sigmay()), ("Rz", sigmaz())]:
            btn = ttk.Button(rot_btn_row, text=f"{axis}(θ)", command=lambda a=axis, o=op: self.apply_rot_gate(a, o))
            btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=3)
            self.rot_buttons[axis] = btn

        info_box = ttk.LabelFrame(right_frame, text="当前量子态信息", padding=8)
        info_box.pack(fill=tk.X, pady=(0, 10))
        self.coord_label = ttk.Label(info_box, text="", justify=tk.LEFT, font=("Consolas", 9))
        self.coord_label.pack(anchor="w")

        seq_box = ttk.LabelFrame(right_frame, text="已点击的门序列", padding=8)
        seq_box.pack(fill=tk.BOTH, expand=True)
        self.seq_text = tk.Text(seq_box, width=32, height=6, wrap=tk.WORD, font=("Consolas", 9), state=tk.DISABLED, bg="#ffffff")
        self.seq_text.pack(fill=tk.BOTH, expand=True)

    def reset_state(self):
        self.state = basis(2, 0)
        self.history = []
        self.update_display()

    def apply_std_gate(self, name):
        self.state = self.gates[name] * self.state
        self.history.append(name)
        self.update_display()

    def apply_rot_gate(self, axis, op):
        try:
            deg = float(self.angle_var.get())
        except ValueError:
            messagebox.showerror("输入错误", "请输入有效的角度数值。")
            return
        self.state = rot_gate(op, deg) * self.state
        deg_str = f"{deg:g}"
        self.history.append(f"{axis}({deg_str}°)")
        self.update_display()

    def get_angles(self):
        x = float(expect(sigmax(), self.state))
        y = float(expect(sigmay(), self.state))
        z = float(expect(sigmaz(), self.state))
        theta = np.degrees(np.arccos(np.clip(z, -1.0, 1.0)))
        phi = np.degrees(np.arctan2(y, x)) % 360.0
        if np.hypot(x, y) < 1e-8:
            phi = 0.0
        return x, y, z, theta, phi

    def update_display(self):
        self.ax.cla()
        b = Bloch(fig=self.fig, axes=self.ax)
        b.vector_color = ["#d62728"]
        b.vector_width = 3
        b.view = [-45, 22]
        b.add_states([self.state])
        b.render()
        self.canvas.draw()

        x, y, z, theta, phi = self.get_angles()
        self.coord_label.config(
            text=(
                f"布洛赫坐标: ({x:+.4f}, {y:+.4f}, {z:+.4f})\n"
                f"极角 θ = {theta:.2f}° ({theta / 180:.2f}π)\n"
                f"方位角 φ = {phi:.2f}° ({phi / 180:.2f}π)"
            )
        )

        seq_str = " → ".join(self.history) if self.history else "（初始态 |0⟩，尚未施加门）"
        self.seq_text.config(state=tk.NORMAL)
        self.seq_text.delete("1.0", tk.END)
        self.seq_text.insert(tk.END, seq_str)
        self.seq_text.config(state=tk.DISABLED)


if __name__ == "__main__":
    root = tk.Tk()
    app = QubitGateApp(root)
    root.mainloop()
