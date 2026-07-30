# ICO 自适应图标生成器

一个基于 Python Tkinter 的桌面 GUI 工具，用于将 PNG 图片一键转换为包含多种分辨率的 **ICO 图标文件** 和 **PNG 图标包**。

---

## ✨ 功能特点

- 🖼️ **拖拽上传** - 支持拖拽 PNG 图片到窗口直接转换
- 🖱️ **点击选择** - 点击窗口区域可打开文件选择对话框
- � **双格式输出** - 同时支持生成 ICO（多尺寸图标文件）和 PNG（多尺寸图标包）
- �📐 **多分辨率 ICO** - 自动生成 10 种分辨率的 ICO 图标（16x16 ~ 256x256）
- 🖼️ **多分辨率 PNG** - 自动生成 8 种常用尺寸的 PNG 图标包（16x16 ~ 1024x1024）
- 🎨 **智能处理** - 自动裁剪非正方形图片为正方形，自动转换 RGBA 模式支持透明背景
- ⚙️ **格式可选** - 可自由勾选生成 ICO、PNG 或两者同时生成
- 📊 **实时进度** - 显示详细的生成进度条和处理状态
- � **自定义输出** - 支持自由选择保存目录，默认为桌面
- 🚫 **防覆盖保护** - 同名文件自动添加序号后缀，不会覆盖已有文件
- 🧵 **多线程处理** - 使用子线程生成图标，界面流畅不卡顿
- �️ **安全验证** - 自动检查文件格式、大小和尺寸是否合规
- �🖥️ **高 DPI 适配** - 支持 Windows 高 DPI 显示，界面清晰

---

## 🚀 快速开始

### 环境要求

- Python 3.8+
- Windows 操作系统（已在 Windows 10/11 测试）

### 安装与运行

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 运行程序
python ICOGenerator.py
```

### 使用步骤

1. **启动程序** - 运行 `ICOGenerator.py` 打开图形界面
2. **导入 PNG 图片** - 将 PNG 图片拖拽到窗口，或点击窗口区域选择文件
3. **选择生成格式** - 勾选需要生成的格式（ICO / PNG，默认两者都生成）
4. **设置保存目录** - 默认保存到桌面，点击「📁 更改」按钮可自定义目录
5. **等待生成** - 程序自动处理图片，显示实时进度
6. **查看结果** - 生成完成后弹窗提示，可一键打开保存目录

### 使用示例

假设你有一张 `logo.png`（800x600 像素）：

```
输入: logo.png (800x600)
  ↓ 自动裁剪为 600x600 正方形
  ↓ 自动转换为 RGBA 模式
  ↓
输出:
  ├── logo.ico          (包含10种尺寸: 256/128/96/64/48/40/32/24/20/16)
  └── logo_png_icons/   (包含8种尺寸的PNG文件)
       ├── 1024x1024.png
       ├── 512x512.png
       ├── 256x256.png
       ├── 128x128.png
       ├── 64x64.png
       ├── 48x48.png
       ├── 32x32.png
       └── 16x16.png
```

---

## 📐 输出尺寸规格

### ICO 图标尺寸（10 种）

| 尺寸 | 用途场景 |
|------|----------|
| 256×256 | Windows Vista/7+ 大图标、Microsoft Store |
| 128×128 | 应用列表、Windows 工具栏 |
| 96×96 | Windows 资源管理器大图标 |
| 64×64 | 桌面快捷方式大图标 |
| 48×48 | Windows XP 资源管理器 |
| 40×40 | Windows 列表视图 |
| 32×32 | 标准应用图标、任务栏 |
| 24×24 | 工具栏小图标 |
| 20×20 | 列表视图小图标 |
| 16×16 | 标题栏、菜单、系统托盘 |

### PNG 图标尺寸（8 种）

| 尺寸 | 用途场景 |
|------|----------|
| 1024×1024 | App Store、macOS 高分辨率 |
| 512×512 | Google Play、macOS Dock |
| 256×256 | 通用大图标 |
| 128×128 | 通用中图标 |
| 64×64 | 通用小图标 |
| 48×48 | Windows 小图标 |
| 32×32 | 系统托盘、列表图标 |
| 16×16 | 最小图标 |

---

## 📦 安装依赖

### 方式一：使用 requirements.txt（推荐）

```bash
pip install -r requirements.txt
```

### 方式二：手动安装

```bash
pip install Pillow>=9.0.0 tkinterdnd2>=0.3.0
```

---

## 🔨 打包发布

### 安装 PyInstaller

```bash
pip install pyinstaller
```

### 一键打包

项目提供了 `ICO一键打包.bat` 脚本，双击即可完成打包。

### 手动打包命令

```bash
pyinstaller --onefile --windowed --icon=ico_ico.ico ^
    --add-data "ico_img.png;." ^
    --add-data "ico_ico.png;." ^
    --add-data "ico_ico.ico;." ^
    --hidden-import=PIL ^
    --hidden-import=tkinterdnd2 ^
    --exclude-module=unittest,test,pydoc,email,http,xml,html,ctypes,distutils,site,lib2to3,pdb,doctest,ensurepip,venv,turtledemo,tkinter.test,tkinter.dnd ^
    --clean --noconfirm ^
    ICOGenerator.py
```

### 打包说明

| 配置项 | 说明 |
|--------|------|
| 打包模式 | `--onefile` 单文件模式 |
| 窗口模式 | `--windowed` 无黑色控制台 |
| 应用图标 | `ico_ico.ico` |
| 资源文件 | 自动包含背景图和图标文件 |
| 输出路径 | `dist/ICOGenerator.exe` |

---

## 📁 项目结构

```
ICOGenerator/
├── ICOGenerator.py      # 主程序文件（GUI + 图标生成逻辑）
├── ICOGenerator.spec     # PyInstaller 打包配置文件
├── ICO一键打包.bat       # 一键打包脚本
├── ico_img.png           # 拖拽区域背景图
├── ico_ico.png           # 窗口图标
├── ico_ico.ico           # 应用图标（打包使用）
├── requirements.txt      # 依赖列表
└── README.md             # 项目说明文档
```

---

## 🛠️ 技术实现

| 技术 | 说明 |
|------|------|
| GUI 框架 | Tkinter + tkinterdnd2 |
| 图片处理 | Pillow (PIL) |
| ICO 生成 | Pillow 的 Image.save() 多分辨率支持 |
| 拖拽功能 | tkinterdnd2 库 |
| 多线程 | threading 模块避免界面卡顿 |
| 高 DPI | ctypes 调用 Windows API |
| 路径兼容 | resource_path() 兼容开发环境与打包环境 |

---

## ⚠️ 注意事项

1. **仅支持 PNG 格式输入** - 其他格式请先转换为 PNG
2. **图片尺寸要求** - 最小 16×16 像素，最大 4096×4096 像素
3. **文件大小限制** - 最大支持 50MB 的 PNG 文件
4. **自动裁剪** - 非正方形图片会自动居中裁剪为正方形
5. **同名保护** - 输出文件若已存在，会自动添加序号后缀（如 `logo_1.ico`）
6. **透明支持** - 自动转换为 RGBA 模式，保留 PNG 原始透明通道
7. **大图片处理** - 超大尺寸图片处理时间较长，请耐心等待

---

## 📄 许可证

本项目基于 [MIT License](LICENSE) 开源。

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

如果这个工具对你有帮助，请给个 ⭐️ Star 支持一下～