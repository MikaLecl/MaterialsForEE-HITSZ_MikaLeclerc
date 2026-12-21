import tkinter as tk
from tkinter import ttk
import numpy as np
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from qutip import basis, sigmax, sigmay, sigmaz, expect, Qobj, Bloch

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def rot_axis(axis, deg):
    nx, ny, nz = axis / np.linalg.norm(axis)
    op = nx * sigmax() + ny * sigmay() + nz * sigmaz()
    return (-1j * np.radians(deg) / 2 * op).expm()


def state_xyz(s):
    return np.array([
        float(expect(sigmax(), s)),
        float(expect(sigmay(), s)),
        float(expect(sigmaz(), s)),
    ])


class TrackingGameApp:
    def __init__(self, root):
        self.root = root
        self.root.title("单比特量子态“追踪赛”")
        self.root.geometry("1160x830")
        self.root.minsize(1000, 740)
        self.root.configure(bg="#f5f5f5")

        self.d1 = 9
        self.alpha_deg = 5 + self.d1
        self.interval_ms = 500
        self.max_steps = 12
        self.tick_ms = 50
        self.timer_id = None
        self.running = False

        self.gates = {
            "X": sigmax(),
            "Y": sigmay(),
            "Z": sigmaz(),
            "H": (sigmax() + sigmaz()) / np.sqrt(2),
            "S": Qobj([[1, 0], [0, 1j]]),
            "T": Qobj([[1, 0], [0, np.exp(1j * np.pi / 4)]]),
            "Rx(+10°)": rot_axis([1, 0, 0], 10),
            "Rx(-10°)": rot_axis([1, 0, 0], -10),
            "Ry(+10°)": rot_axis([0, 1, 0], 10),
            "Ry(-10°)": rot_axis([0, 1, 0], -10),
            "Rz(+10°)": rot_axis([0, 0, 1], 10),
            "Rz(-10°)": rot_axis([0, 0, 1], -10),
        }

        self._build_ui()
        self.new_game()

    def _build_ui(self):
        main_frame = ttk.Frame(self.root, padding=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        main_frame.columnconfigure(0, weight=1, minsize=580)
        main_frame.columnconfigure(1, weight=0, minsize=440)
        main_frame.rowconfigure(0, weight=1)

        left_frame = ttk.Frame(main_frame)
        left_frame.grid(row=0, column=0, sticky="nsew")

        self.fig = plt.Figure(figsize=(5.6, 5.8), dpi=100)
        self.ax = self.fig.add_subplot(111, projection="3d")
        self.canvas = FigureCanvasTkAgg(self.fig, master=left_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        right_frame = ttk.Frame(main_frame, padding=(12, 2, 2, 2))
        right_frame.grid(row=0, column=1, sticky="nsew")

        ttk.Label(right_frame, text="单比特量子态追踪赛", font=("Microsoft YaHei", 12, "bold")).pack(anchor="w", pady=(0, 6))

        param_box = ttk.LabelFrame(right_frame, text="游戏参数设置", padding=6)
        param_box.pack(fill=tk.X, pady=(0, 8))

        self.alpha_var = tk.StringVar(value=str(self.alpha_deg))
        self.interval_var = tk.StringVar(value=f"{self.interval_ms / 1000:.1f}")
        self.maxstep_var = tk.StringVar(value=str(self.max_steps))

        ttk.Label(param_box, text="漂移角 α(°):").grid(row=0, column=0, sticky="w", padx=2)
        ttk.Entry(param_box, textvariable=self.alpha_var, width=5).grid(row=0, column=1, padx=2)
        ttk.Label(param_box, text="间隔(s):").grid(row=0, column=2, sticky="w", padx=2)
        ttk.Entry(param_box, textvariable=self.interval_var, width=5).grid(row=0, column=3, padx=2)
        ttk.Label(param_box, text="步数:").grid(row=0, column=4, sticky="w", padx=2)
        ttk.Entry(param_box, textvariable=self.maxstep_var, width=4).grid(row=0, column=5, padx=2)

        ttk.Button(right_frame, text="开始新局", command=self.new_game).pack(fill=tk.X, pady=(0, 8))

        status_box = ttk.LabelFrame(right_frame, text="实时状态", padding=8)
        status_box.pack(fill=tk.X, pady=(0, 8))

        self.fid_label = ttk.Label(status_box, text="", font=("Microsoft YaHei", 10, "bold"))
        self.fid_label.pack(anchor="w")
        self.step_label = ttk.Label(status_box, text="", font=("Microsoft YaHei", 9))
        self.step_label.pack(anchor="w", pady=(2, 2))
        self.timer_label = ttk.Label(status_box, text="", font=("Microsoft YaHei", 9))
        self.timer_label.pack(anchor="w", pady=(0, 3))
        self.progress = ttk.Progressbar(status_box, maximum=100, value=100)
        self.progress.pack(fill=tk.X, pady=(0, 4))
        self.result_label = ttk.Label(status_box, text="", font=("Microsoft YaHei", 10, "bold"))
        self.result_label.pack(anchor="w")

        std_box = ttk.LabelFrame(right_frame, text="标准单比特门", padding=6)
        std_box.pack(fill=tk.X, pady=(0, 8))
        self.gate_buttons = {}
        for idx, g in enumerate(["X", "Y", "Z", "H", "S", "T"]):
            btn = ttk.Button(std_box, text=g, command=lambda name=g: self.apply_user_gate(name))
            btn.grid(row=idx // 3, column=idx % 3, padx=3, pady=3, sticky="ew")
            self.gate_buttons[g] = btn
        for c in range(3):
            std_box.columnconfigure(c, weight=1)

        rot_box = ttk.LabelFrame(right_frame, text="微调旋转门 (±10°)", padding=6)
        rot_box.pack(fill=tk.X, pady=(0, 8))
        rot_names = ["Rx(+10°)", "Rx(-10°)", "Ry(+10°)", "Ry(-10°)", "Rz(+10°)", "Rz(-10°)"]
        for idx, g in enumerate(rot_names):
            btn = ttk.Button(rot_box, text=g, command=lambda name=g: self.apply_user_gate(name))
            btn.grid(row=idx // 2, column=idx % 2, padx=3, pady=3, sticky="ew")
            self.gate_buttons[g] = btn
        for c in range(2):
            rot_box.columnconfigure(c, weight=1)

        log_box = ttk.LabelFrame(right_frame, text="操作记录", padding=6)
        log_box.pack(fill=tk.BOTH, expand=True)
        self.log_text = tk.Text(log_box, width=36, height=4, wrap=tk.WORD, font=("Consolas", 9), state=tk.DISABLED, bg="#ffffff")
        self.log_text.pack(fill=tk.BOTH, expand=True)

    def new_game(self, seed=None):
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

        try:
            self.alpha_deg = float(self.alpha_var.get())
            self.interval_ms = max(100, int(float(self.interval_var.get()) * 1000))
            self.max_steps = max(1, int(self.maxstep_var.get()))
        except ValueError:
            self.alpha_deg = 14.0
            self.interval_ms = 500
            self.max_steps = 12

        rng = np.random.default_rng(seed)
        th_t = rng.uniform(0.24 * np.pi, 0.42 * np.pi)
        ph_t = rng.uniform(0.0, 2 * np.pi)
        self.target = np.cos(th_t / 2) * basis(2, 0) + np.exp(1j * ph_t) * np.sin(th_t / 2) * basis(2, 1)
        self.target_xyz = state_xyz(self.target)

        raw_axis = rng.normal(size=3)
        self.drift_axis = raw_axis / np.linalg.norm(raw_axis)
        self.drift_gate = rot_axis(self.drift_axis, self.alpha_deg)

        self.state = basis(2, 0)
        self.drift_only = basis(2, 0)
        self.user_traj = [state_xyz(self.state)]
        self.drift_traj = [state_xyz(self.drift_only)]
        self.steps = 0
        self.actions = []
        self.elapsed_ms = 0
        self.running = True
        self.result_text = "进行中（目标：步数 ≤ " + str(self.max_steps) + " 且 F ≥ 0.98）"
        self.result_color = "#1f2937"

        self.update_ui()
        self.schedule_tick()

    def schedule_tick(self):
        if not self.running:
            return
        self.timer_id = self.root.after(self.tick_ms, self.on_tick)

    def on_tick(self):
        if not self.running:
            return
        self.elapsed_ms += self.tick_ms
        if self.elapsed_ms >= self.interval_ms:
            self.elapsed_ms = 0
            self.apply_system_drift()
        else:
            self.update_timer_bar()
        if self.running:
            self.schedule_tick()

    def apply_system_drift(self):
        self.state = self.drift_gate * self.state
        self.drift_only = self.drift_gate * self.drift_only
        self.user_traj.append(state_xyz(self.state))
        self.drift_traj.append(state_xyz(self.drift_only))
        self.check_status()
        self.update_ui()

    def apply_user_gate(self, name):
        if not self.running:
            return
        self.state = self.gates[name] * self.state
        self.steps += 1
        self.actions.append(name)
        self.user_traj.append(state_xyz(self.state))
        self.check_status()
        self.update_ui()

    def fidelity(self):
        return float(abs(self.target.overlap(self.state)) ** 2)

    def check_status(self):
        f = self.fidelity()
        if self.steps <= self.max_steps and f >= 0.98:
            self.running = False
            self.result_text = f"成功追踪！胜利（共 {self.steps} 步，F = {f:.4f}）"
            self.result_color = "#15803d"
        elif f < 0.50:
            self.running = False
            self.result_text = f"追踪失败：保真度跌破 0.50（F = {f:.4f}）"
            self.result_color = "#b91c1c"
        elif self.steps >= self.max_steps:
            self.running = False
            self.result_text = f"追踪失败：步数已用完（F = {f:.4f}）"
            self.result_color = "#b91c1c"

        if not self.running and self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

    def update_timer_bar(self):
        rem = max(0.0, (self.interval_ms - self.elapsed_ms) / 1000.0)
        pct = 100.0 * rem / (self.interval_ms / 1000.0)
        self.timer_label.config(text=f"距下次自动旋转: {rem:.2f} s")
        self.progress["value"] = pct

    def update_ui(self):
        f = self.fidelity()
        self.fid_label.config(text=f"当前保真度 F = {f:.4f}")
        self.step_label.config(text=f"已用步数: {self.steps} / {self.max_steps}")
        self.result_label.config(text=self.result_text, foreground=self.result_color)
        self.update_timer_bar()

        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete("1.0", tk.END)
        self.log_text.insert(tk.END, " → ".join(self.actions) if self.actions else "等待操作...")
        self.log_text.config(state=tk.DISABLED)

        self.ax.cla()
        b = Bloch(fig=self.fig, axes=self.ax)
        b.view = [-45, 22]
        b.vector_color = ["#2ca02c", "#d62728"]
        b.vector_width = 2.6
        b.add_states([self.state, self.target])
        b.render()

        dt = np.array(self.drift_traj)
        ut = np.array(self.user_traj)
        self.ax.plot(dt[:, 1], -dt[:, 0], dt[:, 2], color="gray", ls=":", lw=2.0)
        self.ax.plot(ut[:, 1], -ut[:, 0], ut[:, 2], color="#2ca02c", ls="-", lw=2.4)
        self.ax.scatter([self.target_xyz[1]], [-self.target_xyz[0]], [self.target_xyz[2]],
                        color="#d62728", marker="*", s=180, zorder=10)

        self.ax.legend(handles=[
            Line2D([0], [0], color="gray", ls=":", lw=2, label="系统自动漂移轨迹"),
            Line2D([0], [0], color="#2ca02c", ls="-", lw=2.4, label="用户操作实际轨迹"),
            Line2D([0], [0], color="#d62728", marker="*", ls="", ms=9, label=r"目标态 $|\psi_{\mathrm{target}}\rangle$"),
        ], loc="upper center", bbox_to_anchor=(0.5, 1.15), ncol=2, frameon=True, fontsize=8.5)
        self.fig.subplots_adjust(left=0.02, right=0.98, bottom=0.02, top=0.83)
        self.canvas.draw()


if __name__ == "__main__":
    root = tk.Tk()
    app = TrackingGameApp(root)
    root.mainloop()
