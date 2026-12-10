# banana3-3d-poster

**简体中文** | [English](README_en.md)

> **一张静态照片/商品图 → 原生 RGBA 拆层 + 智能商业排版 → 60fps 杂志 / 电商级 3D 空间文字动态海报（零 AI 变形）**  
> Turn ONE flat portrait or product photo into a 60fps Vogue / luxury e-commerce 3D spatial typography motion poster using Nano Banana 3 native RGBA layers + HyperFrames.

> 🔥 **姊妹开源项目**：如果你想把风景 / 二次元插画做成纯 60fps 2.5D 视差短视频，请看 [banana3-25d-parallax](https://github.com/maobao-ai/banana3-25d-parallax)

![3大商业品类 3D 空间文字动态海报实拍展示](assets/showcase_trio.png)

![原生 RGBA 拆层与 4 层岩石球鞋回叠校验](assets/showcase_layers.png)

---

## 核心功能

* **原生真透明拆层（最多 3 路分批防风控）**：按最多 **3 路并发**调用 Antigravity 内置 `Nano Banana 3`（`image-generator`），无需绿幕抠图，直接输出 4 通道原生 RGBA PNG（发丝、墨镜镜腿、悬浮球鞋零瑕疵）并自动补全被遮挡背景。
* **内置商业美术指导引擎（告别土味促销排版）**：
  * **品类自动匹配字体**：高奢杂志（`Playfair Display` + `Noto Sans SC`）、潮牌墨镜/运动球鞋（`Oswald` + `JetBrains Mono` + `Noto Sans SC`）；
  * **自动吸取原图高光点缀色**：香槟金、晴空冰蓝、熔岩火焰橙，字体自然融进画面光影；
  * **20%–35% 黄金遮挡法则**：巨型主标夹在主体背后且只被发丝/镜框/鞋领轻压底边，一眼清晰可读；
  * **左右双向飞入 + 实体印刷细节**：顶部巨型主标左右合体，卖点块与竖排条形码铭牌、4 字中文压轴 Slogan 分别从左右两侧丝滑飞入。
* **三档 3D 立体感强度（低 / 中 / 高，默认高）**：内置 `low` / `medium` / `high` 三档预设，默认 `high` 开启 **2.2 倍层间视差 + 希区柯克式反向推拉（Dolly-Zoom）+ 主体投射动态阴影 + 32° 侧视真 3D 多层玻璃物理展开**。
* **强制留存提示词 & 独立时间戳归档**：每次任务自动按 `YYYYMMDD_HHMMSS` 建目录并保存 `prompts.md` / `prompts.json`，服务端高峰 503 时可无缝去网页端补拆续跑。

---

## 环境要求

1. **Agent 环境**：[Google Antigravity](https://antigravity.google/)（内置 `Nano Banana 3` 图像编辑能力）
2. **Python 3.10+** 及依赖：
   ```bash
   pip install -r requirements.txt
   ```
   *(依赖：`pillow`、`numpy`)*
3. **Node.js 18+ & HyperFrames**（用于 60fps 矢量排版 3D 视频渲染）
4. **FFmpeg**：需安装并加入系统 `PATH`

---

## 安装方式

### 方式 1：Antigravity 全局安装（推荐）

**Windows (PowerShell):**
```powershell
git clone https://github.com/maobao-ai/banana3-3d-poster.git "$env:USERPROFILE\.gemini\config\skills\banana3-3d-poster"
pip install -r "$env:USERPROFILE\.gemini\config\skills\banana3-3d-poster\requirements.txt"
```

**macOS / Linux:**
```bash
git clone https://github.com/maobao-ai/banana3-3d-poster.git ~/.gemini/config/skills/banana3-3d-poster
pip install -r ~/.gemini/config/skills/banana3-3d-poster/requirements.txt
```

### 方式 2：单项目工作区安装
```bash
git clone https://github.com/maobao-ai/banana3-3d-poster.git .agents/skills/banana3-3d-poster
```

---

## 使用方法

在 Antigravity 对话框中**拖入一张照片或商品图**，一句话即可（可选指定卖点/品类/立体感档次）：

```text
用 banana3-3d-poster 把这张图做成 VOGUE 中英混排 3D 动态杂志封面
```

或电商商品图：

```text
用 banana3-3d-poster 把这张太阳镜图做成中英混排 3D 商业大片，3D感强度选高
```

Agent 将自动执行：
1. 创建 `./3d-poster-tasks/YYYYMMDD_HHMMSS/` 并分析品类、色调与 25% 黄金遮挡区；
2. 保存 `prompts.md` 并以**最多 3 路并发**拆出原生真透明 RGBA 图层；
3. 自动校验 Alpha 通道并生成回叠对比图 `qa/qa_layers_composite.png`；
4. 生成 `poster_config.json` 与真 3D 多层玻璃 HyperFrames 工程，渲染 60fps 成片 `output/poster_3d_60fps.mp4` 及 6 帧质检图。

---

## Author

* X (Twitter): [@maobao_ai](https://x.com/maobao_ai)
* Sister Skill: [banana3-25d-parallax](https://github.com/maobao-ai/banana3-25d-parallax)
* License: [MIT](LICENSE)
