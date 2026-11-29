# 🧲 AntiSlack-Physics-Guard（AI 物理级防摸鱼系统）

> **“只要卸载按钮跑得比鼠标快，就没有人能放弃学习。”**  
> 一个纯 Python 标准库编写、**零第三方依赖（0 `pip install`）**、双击即玩的 Windows 10/11 桌面透明物理整活与防拖延开源套件。

![License: MIT](https://img.shields.io/badge/License-MIT-0EA5E9.svg)
![Python: 3.9+](https://img.shields.io/badge/Python-3.9%2B-22C55E.svg)
![Dependencies: ZERO](https://img.shields.io/badge/Dependencies-ZERO%20(Stdlib%20Only)-FACC15.svg)

---

## ✨ 四大「建议判刑」核心物理模块

| 模块 | 效果描述 | 底层物理 / 系统原理 |
| :--- | :--- | :--- |
| **🎮 1. 长腿逃跑图标 + 影分身高数锁** | 桌面生成透明置顶 `[Steam 游戏]` 图标，鼠标一靠近就长出小红鞋疯狂蛇皮走位；逼急了原地裂变 **8 个旋转影分身**，点错直接红色警报锁屏考微积分！ | Win32 `transparentcolor` 透明穿透层 + 库仑反比斥力场 + 高数题库校验 |
| **🧲 2. 同极磁铁相斥「卸载器」** | `[N极 · 狠心卸载]` 按钮实时计算鼠标距离并施加库仑排斥力满窗口弹射撞墙；同时旁边的绿色 **`[我爱学习！自愿加钟3h]`** 按钮无限充气膨胀直至占满窗口！ | 二维库仑斥力 $F = \frac{k}{r^2 + \epsilon}$ + 刚体完全弹性碰撞（恢复系数 $e=0.92$） |
| **📄 3. 四个 DDL 文档满屏追杀鼠标** | `毕业论文终稿.docx`、`高数微积分.pdf`、`六级真题.doc`、`周一汇报.pptx` 长腿结成包围网，全屏主动追捕你的鼠标指针！ | 环绕相位偏移引力追踪算法（Boids / Attraction Steering） |
| **🛡 4. 保命安全后门（防真砸电脑）** | 任何模式下，只需在键盘上 **1.2 秒内连续快速按 3 次 `Esc` 键**，所有整活图层瞬间清空安全退出！ | 全局事件时间戳滑动窗口检测 |

---

## 🚀 3 秒极速运行（零依赖）

无需安装任何第三方库（仅需 Windows 自带 Python 3.9+）：

```bash
git clone https://github.com/guo061221/AntiSlack-Physics-Guard.git
cd AntiSlack-Physics-Guard
python main.py
```
或者直接双击仓库根目录下的 **`启动防摸鱼桌面.bat`** 即可弹出控制中心！

---

## 🧠 核心物理引擎公式（`antislack/physics.py`）

为了让按钮逃跑得像涂了润滑油一样丝滑且充满物理嘲讽感，本项目没有使用死板的随机瞬移，而是以 `60 FPS` 步进求解二维刚体运动方程：

$$\vec{F}_{\text{repel}} = \frac{k}{\|\vec{p}_{\text{btn}} - \vec{p}_{\text{mouse}}\|^2 + \epsilon} \cdot \hat{u}, \qquad \vec{v}_{t+1} = \gamma \left(\vec{v}_t + \vec{F}_{\text{repel}} \Delta t\right)$$

当按钮撞击窗口四壁时触发弹性反射并伴随高频 `winsound.Beep` 桌球撞击音效，心理破防效果翻倍。

---

## 🤝 社区整活共建（v2.0 悬赏征集中！）

欢迎提 Issue 或 PR 贡献更阴间的防摸鱼功能！目前网友呼声最高的 v2.0 待办清单：
- [ ] **手摇打气筒音量键**：不狂按空格充气就自动静音
- [ ] **物理天平配重输入框**：输密码必须左右字节重量平衡否则滑落清空
- [ ] **回收站嫌弃吐口水拦截器**：把学习资料拖进回收站会被弹回桌面

---

## 📄 License
MIT License — 拿去整蛊室友或怨种朋友前，**请务必告诉他「连按 3 次 Esc 保命」** 😂
