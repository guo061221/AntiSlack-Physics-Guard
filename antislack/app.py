"""
AntiSlack-Physics-Guard — Real Runnable Windows 11 Desktop Troll & Focus Suite
Pure Python Standard Library (tkinter + ctypes + winsound) — Zero pip dependencies!

Emergency Panic Exit: Press [Esc] 3 times rapidly from any window to quit all modes!
"""

import ctypes
import math
import random
import threading
import time
import tkinter as tk
from tkinter import messagebox
import winsound

from antislack.physics import Body2D

# Enable crisp High-DPI awareness on Windows 10/11 (2K/4K screens!)
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass


def play_tone_async(freq: int, dur_ms: int):
    def _run():
        try:
            winsound.Beep(max(37, min(32767, int(freq))), dur_ms)
        except Exception:
            pass
    threading.Thread(target=_run, daemon=True).start()


class PanicEscMixin:
    """Safety backdoor: Pressing Esc 3 times within 1.2 seconds cleanly exits everything!"""
    _esc_times: list = []

    def bind_panic_esc(self, widget: tk.Misc, root_to_close: tk.Tk):
        def _on_esc(_event=None):
            now = time.time()
            PanicEscMixin._esc_times = [t for t in PanicEscMixin._esc_times if now - t < 1.2]
            PanicEscMixin._esc_times.append(now)
            if len(PanicEscMixin._esc_times) >= 3:
                root_to_close.destroy()
        widget.bind_all("<Escape>", _on_esc)


# ==============================================================================
# MODE 1 & 2: TRANSPARENT DESKTOP RUNAWAY GAME ICON + 8 SHADOW CLONES + CALCULUS LOCK!
# ==============================================================================
class RunawayGameOverlay(tk.Toplevel, PanicEscMixin):
    """Spawns a real transparent floating [Steam 游戏] icon directly over your Windows desktop!"""

    TRANSPARENT_KEY = "#010203"

    def __init__(self, master: tk.Tk):
        super().__init__(master)
        self.master_root = master
        self.overrideredirect(True)
        self.attributes("-topmost", True)
        self.attributes("-transparentcolor", self.TRANSPARENT_KEY)

        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f"{sw}x{sh}+0+0")
        self.canvas = tk.Canvas(self, width=sw, height=sh, bg=self.TRANSPARENT_KEY, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.sw, self.sh = sw, sh
        self.body = Body2D(sw * 0.55, sh * 0.45, damping=0.90, restitution=0.92)
        self.dodge_count = 0
        self.clone_mode = False
        self.locked = False
        self.t0 = time.time()

        self.canvas.bind("<Button-1>", self._on_canvas_click)
        self.bind_panic_esc(self, master)
        self._tick()

    def _draw_icon(self, cx: float, cy: float, label: str, panic: bool = True, phase: float = 0.0):
        c = self.canvas
        r = 46
        # Animated running stick legs!
        if panic:
            for side, off in [(-1, 0.0), (1, math.pi)]:
                hx = cx + side * 14
                kx = hx + math.sin(phase + off) * 20
                ky = cy + r + 16 - abs(math.cos(phase + off)) * 6
                fx = kx + math.sin(phase + off - 0.6) * 18
                fy = ky + 16
                c.create_line(hx, cy + r - 4, kx, ky, fill="white", width=4)
                c.create_line(kx, ky, fx, fy, fill="white", width=4)
                c.create_oval(fx - 7, fy - 5, fx + 10, fy + 6, fill="#EF4444", outline="white", width=2)

        # Rounded dark cyber badge
        c.create_rectangle(cx - r, cy - r, cx + r, cy + r, fill="#111C38", outline="#38E0FF", width=3)
        if panic:
            for ex in (cx - 16, cx + 16):
                c.create_oval(ex - 10, cy - 16, ex + 10, cy + 4, fill="white", outline="")
                c.create_oval(ex - 4, cy - 9, ex + 4, cy - 1, fill="#0F172A", outline="")
            c.create_oval(cx - 9, cy + 10, cx + 9, cy + 26, fill="#EF4444", outline="white", width=2)
            c.create_oval(cx + r - 8, cy - r + 6, cx + r + 5, cy - r + 24, fill="#38E0FF", outline="")
        else:
            c.create_text(cx, cy - 4, text="¬‿¬", fill="#FACC15", font=("Microsoft YaHei UI", 18, "bold"))

        c.create_rectangle(cx - 56, cy + r + 38, cx + 56, cy + r + 64, fill="#0F172A", outline="#38E0FF")
        c.create_text(cx, cy + r + 51, text=label, fill="white", font=("Microsoft YaHei UI", 10, "bold"))

    def _on_canvas_click(self, event):
        if self.clone_mode and not self.locked:
            self.locked = True
            play_tone_async(180, 350)
            CalculusPenaltyDialog(self.master_root, on_unlock=self._unlock_clones)

    def _unlock_clones(self):
        self.locked = False
        self.clone_mode = False
        self.dodge_count = 0

    def _tick(self):
        if not self.winfo_exists():
            return
        self.canvas.delete("all")
        mx, my = self.winfo_pointerxy()
        now = time.time() - self.t0

        # subtle safety reminder top-left
        self.canvas.create_rectangle(20, 20, 360, 54, fill="#0F172A", outline="#38BDF8")
        self.canvas.create_text(190, 37, text="防摸鱼桌面运行中 · 连按3次 Esc 紧急退出", fill="#E2E8F0", font=("Microsoft YaHei UI", 10, "bold"))

        if not self.clone_mode:
            dist = self.body.apply_coulomb_repulsion(mx, my, strength=195000.0, radius=260.0)
            bounced = self.body.step_and_bounce(110, 110, self.sw - 110, self.sh - 160)
            if dist < 190 and random.random() < 0.14:
                self.dodge_count += 1
                play_tone_async(520 + (self.dodge_count % 5) * 90, 40)
            if bounced:
                play_tone_async(880, 35)
            if self.dodge_count >= 10:
                self.clone_mode = True
                play_tone_async(660, 120)

            speed = math.hypot(self.body.vx, self.body.vy)
            self._draw_icon(self.body.x, self.body.y, "Steam 游戏 (点我试试)", panic=(speed > 1.5), phase=now * 26.0)
        else:
            # 8 Orbiting Smug Shadow Clones around the cursor!
            for i in range(8):
                ang = i * (math.pi / 4.0) + now * 2.6
                ix = mx + math.cos(ang) * 220
                iy = my + math.sin(ang) * 220
                self._draw_icon(ix, iy, f"影分身 #{i+1} (点错锁屏)", panic=False)

        self.after(16, self._tick)


class CalculusPenaltyDialog(tk.Toplevel):
    """Topmost Red-Alert Calculus Quiz Penalty Lock!"""

    QUIZZES = [
        ("∫ [0 → 1]  3x² dx  等于多少？（输入数字即可解锁）", "1"),
        ("lim (x → 0)  sin(x) / x  等于多少？", "1"),
        ("函数 f(x) = x² + 4x 在 x = 0 处的导数 f'(0) 是多少？", "4"),
    ]

    def __init__(self, master: tk.Tk, on_unlock=None):
        super().__init__(master)
        self.on_unlock = on_unlock
        self.title("防摸鱼精神惩罚锁")
        self.attributes("-topmost", True)
        self.overrideredirect(True)
        self.configure(bg="#0F172A", highlightbackground="#EF4444", highlightthickness=5)

        w, h = 620, 420
        sx = (self.winfo_screenwidth() - w) // 2
        sy = (self.winfo_screenheight() - h) // 2
        self.geometry(f"{w}x{h}+{sx}+{sy}")

        q_text, self.ans = random.choice(self.QUIZZES)

        tk.Label(self, text="⚠ 抓获摸鱼行为！触发高数防沉迷锁 ⚠", bg="#DC2626", fg="white", font=("Microsoft YaHei UI", 14, "bold"), padx=18, pady=8).pack(pady=(24, 14))
        tk.Label(self, text="答对以下微积分基础题即可归还桌面控制权：", bg="#0F172A", fg="#E2E8F0", font=("Microsoft YaHei UI", 12)).pack()
        tk.Label(self, text=q_text, bg="#1E293B", fg="#FACC15", font=("Consolas", 15, "bold"), padx=20, pady=22, wraplength=540).pack(pady=18, padx=28, fill="x")

        self.entry = tk.Entry(self, font=("Consolas", 16, "bold"), justify="center")
        self.entry.pack(pady=8, ipadx=20, ipady=6)
        self.entry.focus_force()

        self.msg = tk.Label(self, text="（保命提示：算不出来可连按 3 次 Esc 紧急撤离）", bg="#0F172A", fg="#94A3B8", font=("Microsoft YaHei UI", 10))
        self.msg.pack(pady=6)

        tk.Button(self, text="提交答案解锁", command=self._check, bg="#0EA5E9", fg="white", font=("Microsoft YaHei UI", 12, "bold"), padx=24, pady=6, relief="flat").pack(pady=10)
        self.entry.bind("<Return>", lambda _e: self._check())

    def _check(self):
        if self.entry.get().strip() == self.ans:
            play_tone_async(1046, 120)
            if self.on_unlock:
                self.on_unlock()
            self.destroy()
        else:
            play_tone_async(150, 260)
            self.msg.config(text="× 答案错误！再算算，不然导师就要收到消息了！", fg="#F87171")


# ==============================================================================
# MODE 3: COULOMB MAGNETIC REPULSION UNINSTALLER + INFLATING "我爱学习" BUTTON!
# ==============================================================================
class MagneticUninstallWindow(tk.Toplevel, PanicEscMixin):
    """The viral uninstaller where [狠心卸载] flees via 1/r^2 repulsion while [我爱学习] inflates!"""

    def __init__(self, master: tk.Tk):
        super().__init__(master)
        self.title("系统设置 // 卸载 AI 物理防摸鱼监工 v1.0")
        self.attributes("-topmost", True)
        self.configure(bg="#F8FAFC")

        self.w, self.h = 780, 560
        sx = (self.winfo_screenwidth() - self.w) // 2
        sy = (self.winfo_screenheight() - self.h) // 2
        self.geometry(f"{self.w}x{self.h}+{sx}+{sy}")
        self.resizable(False, False)

        self.canvas = tk.Canvas(self, width=self.w, height=self.h, bg="#F8FAFC", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.btn_body = Body2D(220.0, 340.0, damping=0.92, restitution=0.92)
        self.inflate_scale = 1.0
        self.accepted = False
        self.t0 = time.time()

        self.canvas.bind("<Button-1>", self._on_click)
        self.bind_panic_esc(self, master)
        self._tick()

    def _on_click(self, event):
        if self.accepted:
            self.destroy()
            return
        # Check if click landed inside the giant green button
        gx0, gy0, gx1, gy1 = self._green_rect()
        if gx0 <= event.x <= gx1 and gy0 <= event.y <= gy1:
            self.accepted = True
            play_tone_async(784, 120)
            play_tone_async(1046, 220)

    def _green_rect(self):
        gw = int(210 * self.inflate_scale)
        gh = int(78 * self.inflate_scale)
        cx, cy = 540, 350
        return max(30, cx - gw // 2), max(95, cy - gh // 2), min(self.w - 30, cx + gw // 2), min(self.h - 30, cy + gh // 2)

    def _tick(self):
        if not self.winfo_exists():
            return
        c = self.canvas
        c.delete("all")

        c.create_rectangle(0, 0, self.w, 64, fill="#1E293B", outline="")
        c.create_text(28, 32, anchor="w", text="控制面板  //  卸载 AI 物理防摸鱼监工 v1.0", fill="white", font=("Microsoft YaHei UI", 13, "bold"))
        c.create_text(self.w // 2, 102, text="真要卸载并放弃你今晚的 DDL 吗？", fill="#0F172A", font=("Microsoft YaHei UI", 16, "bold"))

        if self.accepted:
            c.create_rectangle(90, 170, self.w - 90, 410, fill="#0F172A", outline="#FACC15", width=4)
            c.create_text(self.w // 2, 245, text="🎉 恭喜宿主自愿加钟 3 小时！", fill="#FACC15", font=("Microsoft YaHei UI", 22, "bold"))
            c.create_text(self.w // 2, 315, text="（点击任意处返回控制中心 · 连按3次 Esc 彻底退出）", fill="#4ADE80", font=("Microsoft YaHei UI", 12))
            return

        # Convert global pointer to window-local coordinates
        mx = self.winfo_pointerx() - self.winfo_rootx()
        my = self.winfo_pointery() - self.winfo_rooty()

        dist = self.btn_body.apply_coulomb_repulsion(mx, my, strength=135000.0, radius=230.0)
        bounced = self.btn_body.step_and_bounce(95, 165, self.w - 95, self.h - 65)
        if dist < 210:
            self.inflate_scale = min(3.4, self.inflate_scale + 0.012)
        if bounced:
            play_tone_async(1150, 25)

        # Draw inflating [我爱学习] green button
        gx0, gy0, gx1, gy1 = self._green_rect()
        c.create_rectangle(gx0, gy0, gx1, gy1, fill="#16A34A", outline="#86EFAC", width=4)
        f_sz = min(34, int(15 * self.inflate_scale))
        c.create_text((gx0 + gx1) // 2, (gy0 + gy1) // 2 - 14, text="我爱学习！", fill="white", font=("Microsoft YaHei UI", f_sz, "bold"))
        c.create_text((gx0 + gx1) // 2, (gy0 + gy1) // 2 + 22, text="自愿锁屏加钟 3 小时", fill="#FEF08A", font=("Microsoft YaHei UI", 11, "bold"))

        # Draw fleeing [N极 · 狠心卸载] button + pulsing magnetic field rings!
        bx, by = self.btn_body.x, self.btn_body.y
        now = time.time() - self.t0
        for ring in range(1, 4):
            rr = 56 + ring * 20 + int((now * 70) % 20)
            c.create_oval(bx - rr, by - rr, bx + rr, by + rr, outline="#38BDF8", width=2)
        c.create_rectangle(bx - 76, by - 28, bx + 76, by + 28, fill="#E2E8F0", outline="#0284C7", width=3)
        c.create_text(bx, by, text="N极 · 狠心卸载", fill="#0F172A", font=("Microsoft YaHei UI", 11, "bold"))

        self.after(16, self._tick)


# ==============================================================================
# MODE 4: SPRINTING THESIS DOCUMENTS CHASING YOUR MOUSE ACROSS THE DESKTOP!
# ==============================================================================
class ChasingDocsOverlay(tk.Toplevel, PanicEscMixin):
    TRANSPARENT_KEY = "#010203"

    def __init__(self, master: tk.Tk):
        super().__init__(master)
        self.overrideredirect(True)
        self.attributes("-topmost", True)
        self.attributes("-transparentcolor", self.TRANSPARENT_KEY)

        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        self.geometry(f"{sw}x{sh}+0+0")
        self.canvas = tk.Canvas(self, width=sw, height=sh, bg=self.TRANSPARENT_KEY, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        names = ["毕业论文终稿.docx", "高数微积分.pdf", "英语六级真题.doc", "周一汇报PPT.pptx"]
        self.docs = [
            (name, Body2D(random.randint(150, sw - 150), random.randint(150, sh - 150), damping=0.96))
            for name in names
        ]
        self.t0 = time.time()
        self.bind_panic_esc(self, master)
        self._tick()

    def _tick(self):
        if not self.winfo_exists():
            return
        c = self.canvas
        c.delete("all")
        mx, my = self.winfo_pointerxy()
        now = time.time() - self.t0

        c.create_rectangle(20, 20, 410, 54, fill="#7F1D1D", outline="#F87171")
        c.create_text(215, 37, text="⚠ DDL 追杀模式运行中 · 连按3次 Esc 紧急撤离", fill="white", font=("Microsoft YaHei UI", 10, "bold"))

        for idx, (name, body) in enumerate(self.docs):
            # Offset target slightly per doc so they surround the cursor in a pack!
            ang = idx * (math.pi / 2.0) + now * 1.5
            tx = mx + math.cos(ang) * 65
            ty = my + math.sin(ang) * 65
            body.apply_attraction(tx, ty, accel=0.72 + idx * 0.12, max_speed=11.5)
            body.step_and_bounce(60, 60, self.winfo_screenwidth() - 60, self.winfo_screenheight() - 90)

            x, y = body.x, body.y
            # Running stick legs
            ph = now * 26.0 + idx
            c.create_line(x - 10, y + 34, x - 10 + math.sin(ph) * 16, y + 58, fill="white", width=3)
            c.create_line(x + 10, y + 34, x + 10 - math.sin(ph) * 16, y + 58, fill="white", width=3)
            # Word Doc icon
            c.create_rectangle(x - 28, y - 34, x + 28, y + 34, fill="#F8FAFC", outline="#2563EB", width=3)
            c.create_rectangle(x - 34, y - 16, x - 2, y + 16, fill="#2563EB", outline="")
            c.create_text(x - 18, y, text="W", fill="white", font=("Consolas", 13, "bold"))
            c.create_rectangle(x - 62, y + 60, x + 62, y + 82, fill="#0F172A", outline="")
            c.create_text(x, y + 71, text=name, fill="#FACC15", font=("Microsoft YaHei UI", 9, "bold"))

        self.after(16, self._tick)


# ==============================================================================
# CONTROL PANEL LAUNCHER GUI
# ==============================================================================
class ControlCenterApp(PanicEscMixin):
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("AntiSlack-Physics-Guard // AI 物理级防摸鱼监工台 v1.0")
        self.root.geometry("560x520+120+120")
        self.root.configure(bg="#0F172A")
        self.root.resizable(False, False)
        self.bind_panic_esc(self.root, self.root)

        tk.Label(self.root, text="AI 物理级防摸鱼系统 v1.0", bg="#0F172A", fg="#38E0FF", font=("Microsoft YaHei UI", 20, "bold")).pack(pady=(26, 6))
        tk.Label(self.root, text="Open-Source Desktop Physics Troll Engine · 纯标准库零依赖", bg="#0F172A", fg="#94A3B8", font=("Microsoft YaHei UI", 10)).pack(pady=(0, 20))

        btns = [
            ("🎮 启动模式 1：长腿逃跑图标 + 影分身高数锁", "#0284C7", lambda: RunawayGameOverlay(self.root)),
            ("🧲 启动模式 2：同极磁铁相斥「卸载界面」", "#7C3AED", lambda: MagneticUninstallWindow(self.root)),
            ("📄 启动模式 3：四个 DDL 文档满屏追杀鼠标", "#DC2626", lambda: ChasingDocsOverlay(self.root)),
            ("🔥 一键全开：地狱级防摸鱼终极形态！", "#D97706", self._all_chaos),
        ]
        for txt, col, cmd in btns:
            tk.Button(
                self.root, text=txt, command=cmd, bg=col, fg="white",
                activebackground="#334155", activeforeground="white",
                font=("Microsoft YaHei UI", 12, "bold"), width=38, pady=10, relief="flat", cursor="hand2"
            ).pack(pady=8)

        tk.Label(
            self.root,
            text="🛡 保命安全后门：任何时候连续快速按 3 次 [Esc] 键即可瞬间清空退出！",
            bg="#1E293B", fg="#4ADE80", font=("Microsoft YaHei UI", 10, "bold"), padx=14, pady=10
        ).pack(pady=(22, 10), padx=28, fill="x")

    def _all_chaos(self):
        RunawayGameOverlay(self.root)
        ChasingDocsOverlay(self.root)
        MagneticUninstallWindow(self.root)

    def run(self):
        self.root.mainloop()
