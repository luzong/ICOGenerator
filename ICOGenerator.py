# -*- coding: utf-8 -*-
# ICO图标生成器 - 拖入PNG自动生成多分辨率ICO
# 这是一个基于Tkinter的桌面GUI工具，用于将PNG图片转换为包含多种分辨率的ICO图标文件

# 导入操作系统相关模块，用于文件路径处理、目录创建和打开文件
import os
# 导入系统相关模块，用于获取Python运行环境和打包后的临时目录
import sys
# 导入tkinter模块并设置别名为tk，用于GUI界面开发
import tkinter as tk
# 从tkinter库导入所需组件：主窗口、标签、框架、字符串变量、按钮、文件对话框、消息框
from tkinter import Tk, Label, Frame, StringVar, Button, filedialog, messagebox
# 从tkinterdnd2库导入拖拽相关组件，实现文件拖拽功能
from tkinterdnd2 import DND_FILES, TkinterDnD
# 从tkinter.ttk导入进度条组件
from tkinter.ttk import Progressbar
# 从PIL库导入Image和ImageTk，用于图片处理和显示
from PIL import Image, ImageTk


def resource_path(relative_path):
    """获取资源的绝对路径，兼容开发环境和 PyInstaller 打包后"""
    # 尝试获取PyInstaller打包后的临时目录
    try:
        base_path = sys._MEIPASS
    # 如果不是打包环境（即开发环境），则使用当前目录
    except AttributeError:
        base_path = os.path.abspath(".")
    # 返回资源的绝对路径
    return os.path.join(base_path, relative_path)


class ICOGenerator:
    # ICO生成器类，负责整个GUI界面和ICO生成逻辑
    def __init__(self, root):
        # 将主窗口对象保存为实例属性
        self.root = root
        # 设置窗口标题
        self.root.title("ICO自适应图标生成器 - 拖入PNG自动生成")
        # 设置窗口固定大小为500x395像素（宽x高）
        self.root.geometry("500x395")
        # 设置窗口大小不可调整（宽、高都固定）
        self.root.resizable(False, False)

        # ========== 窗口图标（使用 ico_ico.png） ==========
        # 定义窗口图标路径
        icon_path = resource_path("ico_ico.png")
        # 检查图标文件是否存在
        if os.path.exists(icon_path):
            try:
                # 加载图标图片为PhotoImage对象
                self.icon_img = tk.PhotoImage(file=icon_path)
                # 设置窗口图标，False表示不应用于所有顶层窗口
                self.root.iconphoto(False, self.icon_img)
            except Exception as e:
                # 捕获并打印图标加载异常信息
                print(f"窗口图标加载失败: {e}")

        # ========== 状态变量 ==========
        # 定义实例变量：当前处理的图片路径（StringVar用于Tkinter动态绑定）
        self.input_path = StringVar()
        # 定义实例变量：ICO文件保存目录（StringVar用于Tkinter动态绑定）
        self.output_path = StringVar()
        # 定义实例变量：状态栏文字（StringVar用于Tkinter动态绑定）
        self.status_text = StringVar()
        
        # 设置输入路径提示文字
        self.input_path.set("请拖拽PNG图片到此处生成全尺寸自适应ICO图标")
        # 获取用户桌面路径作为默认输出目录
        desktop = os.path.expanduser("~/Desktop")
        # 设置默认输出目录到桌面
        self.output_path.set(desktop)
        # 设置状态栏初始文字为"就绪"
        self.status_text.set("✅ 就绪")

        # ========== 拖拽区域 ==========
        # 创建一个固定大小的框架作为拖拽区域容器，宽度500高度280，无边框
        drop_frame = Frame(root, width=500, height=280, bd=0)
        # 将框架放置到窗口，上下左右外边距均为0
        drop_frame.pack(pady=0, padx=0)
        # 锁定框架尺寸为500x280，防止内部组件拉伸框架
        drop_frame.pack_propagate(False)

        # 加载背景图
        # 定义背景图片路径
        bg_img_path = resource_path("ico_img.png")
        # 初始化背景图片对象为None
        self.bg_photo = None
        # 检查背景图片文件是否存在
        if os.path.exists(bg_img_path):
            try:
                # 加载背景图片为PhotoImage对象
                self.bg_photo = tk.PhotoImage(file=bg_img_path)
            except Exception as e:
                # 捕获并打印背景图加载异常信息
                print(f"背景图加载失败: {e}")

        # 创建拖拽标签
        # 如果背景图加载成功，使用背景图作为标签
        if self.bg_photo:
            # 创建显示背景图的标签，白色背景，手型光标
            self.drop_label = Label(drop_frame, image=self.bg_photo, bg="#ffffff", cursor="hand2")
        # 如果没有背景图，使用文字提示
        else:
            # 创建显示文字提示的标签
            self.drop_label = Label(
                drop_frame,
                text="🖼️ 拖拽 PNG 图片到这里\n或点击选择文件",  # 标签显示文字
                font=("微软雅黑", 16),  # 微软雅黑字体16号
                bg="#f0f8ff",  # 浅蓝色背景
                fg="#666",  # 灰色文字
                cursor="hand2"  # 手型光标
            )
        # 将标签铺满整个拖拽框架区域
        self.drop_label.pack(expand=True, fill="both")

        # 注册拖拽事件
        # 为拖拽框架注册文件拖拽目标类型（DND_FILES表示接受文件）
        drop_frame.drop_target_register(DND_FILES)
        # 绑定拖拽事件到框架，当文件拖放到框架时触发on_file_drop方法
        drop_frame.dnd_bind("<<Drop>>", self.on_file_drop)
        # 为拖拽标签也注册文件拖拽目标类型
        self.drop_label.drop_target_register(DND_FILES)
        # 绑定拖拽事件到标签，确保整个区域都能响应拖拽
        self.drop_label.dnd_bind("<<Drop>>", self.on_file_drop)
        # 绑定鼠标左键点击事件，点击标签时触发文件选择对话框
        self.drop_label.bind("<Button-1>", self.click_open_file)

        # ========== 文件路径显示 ==========
        # 创建文件路径显示区域的框架
        path_frame = Frame(root, width=500)
        # 将框架放置到窗口，上下外边距5，左右外边距10，水平填充
        path_frame.pack(pady=5, padx=10, fill="x")
        # 创建"当前文件："标签，使用微软雅黑字体9号
        Label(path_frame, text="当前文件：", font=("微软雅黑", 9)).pack(side="left")
        # 创建显示当前文件名的标签，动态绑定self.input_path变量，蓝色文字
        Label(path_frame, textvariable=self.input_path, font=("微软雅黑", 9), fg="#0066cc").pack(side="left", padx=5, fill="x", expand=True)

        # ========== 输出目录选择 ==========
        # 创建输出目录选择区域的框架
        out_frame = Frame(root, width=500)
        # 将框架放置到窗口，上下外边距5，左右外边距10，水平填充
        out_frame.pack(pady=5, padx=10, fill="x")
        # 创建"保存目录："标签，使用微软雅黑字体9号
        Label(out_frame, text="保存目录：", font=("微软雅黑", 9)).pack(side="left")
        # 创建显示保存目录的标签，动态绑定self.output_path变量，深灰色文字
        Label(out_frame, textvariable=self.output_path, font=("微软雅黑", 9), fg="#333").pack(side="left", padx=5, fill="x", expand=True)
        # 创建"📁 更改目录"按钮，点击时调用select_output_dir方法
        Button(out_frame, text="📁 更改目录", command=self.select_output_dir, font=("微软雅黑", 9)).pack(side="right")


        # ========== 底部状态栏（保留"就绪"） ==========
        # 创建状态栏框架，宽度500高度25，1像素边框，凹陷效果
        status_frame = Frame(root, width=500, height=25, bd=1, relief="sunken")
        # 将状态栏放置到窗口，上下外边距5，左右外边距10，水平填充
        status_frame.pack(pady=5, padx=10, fill="x")
        # 创建状态文字标签，动态绑定self.status_text变量
        Label(status_frame, textvariable=self.status_text, font=("微软雅黑", 8), fg="#555").pack(side="left", padx=5)

        # 存储当前选中的图片路径，初始化为None
        self.current_image_path = None
        # 设置生成状态标志位，False表示当前未在生成
        self.is_generating = False  # 防止重复生成

    # ========== 点击选择文件 ==========
    def click_open_file(self, event=None):
        """点击选择PNG图片"""
        # 弹出文件选择对话框，只允许选择单个PNG文件
        file_path = filedialog.askopenfilename(
            title="选择PNG图片",  # 对话框标题
            filetypes=[("PNG图片", "*.png"), ("所有文件", "*.*")]  # 文件类型过滤器
        )
        # 如果用户选择了文件，则处理该图片
        if file_path:
            self.process_image(file_path)

    # ========== 选择输出目录 ==========
    def select_output_dir(self):
        """选择输出目录"""
        # 弹出目录选择对话框
        folder = filedialog.askdirectory(title="选择ICO保存目录")
        # 如果用户选择了目录，更新输出路径变量和状态栏
        if folder:
            self.output_path.set(folder)
            self.status_text.set(f"📁 保存目录: {folder}")

    # ========== 拖拽文件事件 ==========
    def on_file_drop(self, event):
        """拖拽文件触发"""
        # 如果当前正在生成中，则忽略拖拽事件，避免冲突
        if self.is_generating:
            return
            
        # 解析拖拽事件中的文件路径列表
        file_paths = self.root.tk.splitlist(event.data)
        # 如果没有文件路径，直接返回
        if not file_paths:
            return
        
        # 获取第一个文件路径（只处理第一个文件）
        file_path = file_paths[0]
        
        # 检查是否是PNG
        if not file_path.lower().endswith(".png"):
            # 弹出警告提示框，告知用户需要PNG格式
            messagebox.showwarning("提示", "请拖拽PNG格式的图片！")
            # 更新状态栏文字提示
            self.status_text.set("❌ 不支持的文件格式，请拖拽PNG")
            return
        
        # 调用处理图片方法
        self.process_image(file_path)

    # ========== 处理图片（自动生成） ==========
    def process_image(self, file_path):
        """处理图片并自动生成ICO"""
        # 如果当前正在生成中，则忽略新的处理请求
        if self.is_generating:
            return
            
        # 检查图片文件是否存在
        if not os.path.exists(file_path):
            # 弹出错误提示框
            messagebox.showerror("错误", "图片文件不存在！")
            return

        # 保存当前处理的图片路径
        self.current_image_path = file_path
        # 更新输入路径显示为文件名
        self.input_path.set(os.path.basename(file_path))
        # 更新状态栏显示正在生成的提示
        self.status_text.set(f"⏳ 正在生成: {os.path.basename(file_path)}")
        # 重置进度条为0
        self.progress_bar["value"] = 0
        # 设置生成状态为True，防止重复触发
        self.is_generating = True
        # 强制刷新GUI界面
        self.root.update()

        # 延迟执行生成，让UI先更新
        self.root.after(100, self.generate_ico)

    # ========== 生成ICO ==========
    def generate_ico(self):
        """生成多分辨率ICO文件"""
        try:
            # 打开原始图片
            img = Image.open(self.current_image_path)
            
            # 确保是RGBA模式（支持透明）
            if img.mode != 'RGBA':
                img = img.convert('RGBA')

            # 定义所有需要的尺寸
            sizes = [
                (256, 256), (128, 128), (96, 96), (64, 64), (48, 48),
                (40, 40), (32, 32), (24, 24), (20, 20), (16, 16)
            ]

            total = len(sizes)
            
            # 生成每个尺寸的图片
            icons = []
            for i, size in enumerate(sizes):
                progress = int(((i + 1) / total) * 100)
                self.progress_bar["value"] = progress
                self.status_text.set(f"⏳ 生成 {size[0]}x{size[1]} ({i+1}/{total})")
                self.root.update()

                resized = img.resize(size, Image.Resampling.LANCZOS)
                icons.append(resized)

            # 生成输出路径
            base_name = os.path.splitext(os.path.basename(self.current_image_path))[0]
            output_file = os.path.join(self.output_path.get(), f"{base_name}.ico")

            # 防止覆盖
            if os.path.exists(output_file):
                counter = 1
                while os.path.exists(output_file):
                    output_file = os.path.join(self.output_path.get(), f"{base_name}_{counter}.ico")
                    counter += 1

            # 保存为多分辨率 ICO
            self.status_text.set("⏳ 保存ICO文件...")
            self.root.update()

            icons[0].save(
                output_file,
                format="ICO",
                sizes=sizes,
                append_images=icons[1:]
            )

            # 完成
            self.progress_bar["value"] = 100
            self.status_text.set(f"✅ 已生成: {os.path.basename(output_file)}")
            self.is_generating = False

            # 弹出确认对话框
            size_info = ', '.join([f'{s[0]}x{s[1]}' for s in sizes])
            result = messagebox.askyesno(
                "✅ 生成完成",
                f"ICO图标生成成功！\n\n"
                f"文件名: {os.path.basename(output_file)}\n"
                f"包含尺寸: {size_info}\n"
                f"保存位置: {self.output_path.get()}\n\n"
                f"是否立即打开保存目录？"
            )
            
            if result:
                self.open_output_folder()

        except Exception as e:
            messagebox.showerror("错误", f"生成ICO失败：\n{str(e)}")
            self.status_text.set("❌ 生成失败")
            self.progress_bar["value"] = 0
            self.is_generating = False

    # ========== 打开输出目录 ==========
    def open_output_folder(self):
        """打开输出目录"""
        output_dir = self.output_path.get()
        if not os.path.exists(output_dir):
            try:
                os.makedirs(output_dir)
            except Exception as e:
                messagebox.showerror("错误", f"无法创建目录：\n{str(e)}")
                return
        
        try:
            os.startfile(output_dir)
        except Exception as e:
            messagebox.showerror("错误", f"无法打开目录：\n{str(e)}")


# ========== 程序入口 ==========
if __name__ == "__main__":
    # 创建支持拖拽功能的Tkinter主窗口
    window = TkinterDnD.Tk()
    # 创建ICO生成器实例
    app = ICOGenerator(window)
    # 启动Tkinter事件循环，保持窗口显示
    window.mainloop()