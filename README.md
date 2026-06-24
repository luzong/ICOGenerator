# ICOGenerator - ICO自适应图标生成器

一个基于Python Tkinter的桌面GUI工具，用于将PNG图片自动转换为包含多种分辨率的ICO图标文件。

## 功能特点

- 🖼️ **拖拽上传** - 支持拖拽PNG图片到窗口进行转换
- 🖱️ **点击选择** - 点击空白区域可打开文件选择对话框
- 📐 **多分辨率输出** - 自动生成256x256、128x128、96x96、64x64、48x48、40x40、32x32、24x24、20x20、16x16等10种分辨率
- 🎨 **透明支持** - 自动转换RGBA模式，支持透明背景
- 📊 **实时进度** - 显示生成进度条和处理状态
- 📁 **自定义输出** - 支持选择ICO文件保存目录
- 🚫 **防覆盖保护** - 同名文件自动添加序号后缀
- 🖥️ **跨平台兼容** - 兼容Windows开发环境和PyInstaller打包环境

## 生成的ICO尺寸

| 尺寸 | 用途 |
|------|------|
| 256x256 | Windows Vista/7+ 大图标、商店图标 |
| 128x128 | 应用列表、Windows 工具栏 |
| 96x96 | Windows 资源管理器大图标 |
| 64x64 | 桌面快捷方式大图标 |
| 48x48 | Windows XP 资源管理器 |
| 40x40 | Windows 列表视图 |
| 32x32 | 标准应用图标 |
| 24x24 | 工具栏小图标 |
| 20x20 | 列表视图小图标 |
| 16x16 | 标题栏、菜单图标 |

## 安装依赖

### 方式一：使用 pip 安装

```bash
pip install Pillow tkinterdnd2
```

### 方式二：使用 requirements.txt

```bash
pip install -r requirements.txt
```

## 打包发布

### 安装PyInstaller

```bash
pip install pyinstaller
```

### 打包命令

```powershell
pyinstaller --onefile --windowed --icon=ico_ico.ico --add-data "ico_img.png;." --add-data "ico_ico.png;." --add-data "ico_ico.ico;." --hidden-import=PIL --hidden-import=tkinterdnd2 --exclude-module=unittest,test,pydoc,email,http,xml,html,ctypes,distutils,site,lib2to3,pdb,doctest,ensurepip,venv,turtledemo,tkinter.test,tkinter.dnd --clean --noconfirm ICOGenerator.py
```

### 打包说明

- **打包配置文件**：`ICOGenerator.spec`
- **资源文件**：自动包含 `ico_img.png`、`ico_ico.png`、`ico_ico.ico`
- **隐藏导入**：Pillow 和 tkinterdnd2
- **输出目录**：`dist/ICOGenerator.exe`
- **无控制台窗口**：打包后为纯GUI应用，无黑色控制台窗口

### 手动打包（备用）

如果需要手动配置打包参数：

```bash
pyinstaller --name=ICOGenerator \
            --onefile \
            --windowed \
            --icon=ico_ico.ico \
            --add-data=ico_img.png;. \
            --add-data=ico_ico.png;. \
            --add-data=ico_ico.ico;. \
            --hidden-import=PIL \
            --hidden-import=tkinterdnd2 \
            ICOGenerator.py
```

## 使用方法

### 运行程序

```bash
python ICOGenerator.py
```

### 使用步骤

1. **启动程序** - 运行 `ICOGenerator.py`
2. **选择PNG文件** - 拖拽PNG图片到窗口或点击窗口选择文件
3. **选择保存目录** - 默认保存到桌面，可点击"📁 更改目录"按钮更改
4. **等待生成** - 程序会自动生成10种分辨率的ICO文件
5. **查看结果** - 生成完成后会提示是否打开保存目录

## 文件说明

| 文件 | 说明 |
|------|------|
| `ICOGenerator.py` | 主程序文件 |
| `ICOGenerator.spec` | PyInstaller打包配置文件 |
| `ico_img.png` | 拖拽区域背景图（必选，打包时包含） |
| `ico_ico.png` | 窗口图标（可选） |
| `ico_ico.ico` | 应用图标（必选，打包时使用） |
| `requirements.txt` | 依赖列表 |

## 依赖列表

| 依赖包 | 版本 | 说明 |
|--------|------|------|
| Pillow | >=9.0.0 | 图片处理核心库 |
| tkinterdnd2 | >=0.3.0 | 拖拽功能支持 |

## 技术实现

- **GUI框架**: Tkinter + tkinterdnd2
- **图片处理**: Pillow (PIL)
- **ICO生成**: Pillow的Image.save()支持多分辨率ICO格式
- **跨平台**: 使用resource_path()兼容PyInstaller打包

## 注意事项

1. 仅支持PNG格式输入（其他格式请先转换为PNG）
2. ICO文件会在原PNG文件名基础上添加.ico扩展名
3. 同名ICO文件会自动添加_1、_2等序号后缀
4. 大尺寸图片处理可能需要较长时间
5. 生成的ICO文件兼容Windows各版本系统

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！