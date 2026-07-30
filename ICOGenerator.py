# -*- coding: utf-8 -*-
# ICO图标生成器 - 拖入PNG自动生成多分辨率ICO+PNG
# 这是一个基于Tkinter的桌面GUI工具，用于将PNG图片转换为包含多种分辨率的图标文件

import os
import sys
import tkinter as tk
from tkinter import Tk, Label, Frame, StringVar, Button, filedialog, messagebox
from tkinterdnd2 import DND_FILES, TkinterDnD
from tkinter.ttk import Progressbar
from PIL import Image, ImageTk
import threading


def resource_path(relative_path):
    """获取资源的绝对路径，兼容开发环境和 PyInstaller 打包后"""
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


class ICOGenerator:
    # ICO生成器类，负责整个GUI界面和ICO生成逻辑
    def __init__(self, root):
        self.root = root
        self.root.title("ICO图标生成器 - 拖入PNG自动生成ICO+PNG")
        self.root.geometry("500x520")
        self.root.resizable(False, False)
        
        # 最大支持尺寸
        self.MAX_SIZE = 4096
        self.MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB

        # ========== 窗口图标 ==========
        icon_path = resource_path("ico_ico.png")
        if os.path.exists(icon_path):
            try:
                self.icon_img = tk.PhotoImage(file=icon_path)
                self.root.iconphoto(False, self.icon_img)
            except Exception as e:
                print(f"窗口图标加载失败: {e}")

        # ========== 状态变量 ==========
        self.input_path = StringVar()
        self.output_path = StringVar()
        self.status_text = StringVar()
        
        self.input_path.set("请拖拽PNG图片到上方区域")
        desktop = os.path.expanduser("~/Desktop")
        self.output_path.set(desktop)
        self.status_text.set("✅ 就绪")

        # ========== 生成选项变量 ==========
        self.gen_ico = tk.BooleanVar(value=True)   # 默认生成ICO
        self.gen_png = tk.BooleanVar(value=True)   # 默认生成PNG

        # ICO预设尺寸
        self.ico_sizes = [
            (256, 256), (128, 128), (96, 96), (64, 64), (48, 48),
            (40, 40), (32, 32), (24, 24), (20, 20), (16, 16)
        ]
        
        # PNG预设尺寸（常用图标尺寸）
        self.png_sizes = [
            (1024, 1024),  # App Store
            (512, 512),    # Google Play / macOS
            (256, 256),    # 通用大图标
            (128, 128),    # 通用中图标
            (64, 64),      # 通用小图标
            (48, 48),      # Windows 小图标
            (32, 32),      # 系统托盘 / 列表图标
            (16, 16),      # 最小图标
        ]

        # ========== 拖拽区域 ==========
        drop_frame = Frame(root, width=500, height=260, bd=0)
        drop_frame.pack(pady=(5, 0), padx=0)
        drop_frame.pack_propagate(False)

        # 加载背景图
        bg_img_path = resource_path("ico_img.png")
        self.bg_photo = None
        if os.path.exists(bg_img_path):
            try:
                self.bg_photo = tk.PhotoImage(file=bg_img_path)
            except Exception as e:
                print(f"背景图加载失败: {e}")

        # 创建拖拽标签
        if self.bg_photo:
            self.drop_label = Label(drop_frame, image=self.bg_photo, bg="#ffffff", cursor="hand2")
        else:
            self.drop_label = Label(
                drop_frame,
                text="🖼️ 拖拽 PNG 图片到这里\n或点击选择文件",
                font=("微软雅黑", 14),
                bg="#f0f8ff",
                fg="#666",
                cursor="hand2"
            )
        self.drop_label.pack(expand=True, fill="both")

        # 注册拖拽事件
        drop_frame.drop_target_register(DND_FILES)
        drop_frame.dnd_bind("<<Drop>>", self.on_file_drop)
        self.drop_label.drop_target_register(DND_FILES)
        self.drop_label.dnd_bind("<<Drop>>", self.on_file_drop)
        self.drop_label.bind("<Button-1>", self.click_open_file)

        # ========== 当前文件信息（移到上方） ==========
        file_info_frame = Frame(root, width=500)
        file_info_frame.pack(pady=(8, 0), padx=10, fill="x")
        
        # 文件图标和标签
        Label(file_info_frame, text="📄 当前文件：", font=("微软雅黑", 9, "bold")).pack(side="left")
        
        # 文件名标签（可复制样式）
        self.file_label = Label(
            file_info_frame, 
            textvariable=self.input_path, 
            font=("微软雅黑", 9), 
            fg="#0066cc",
            anchor="w"
        )
        self.file_label.pack(side="left", padx=5, fill="x", expand=True)

        # ========== 支持格式提示（紧跟在文件信息下方） ==========
        format_info_frame = Frame(root, width=500)
        format_info_frame.pack(pady=(3, 0), padx=10, fill="x")
        
        Label(
            format_info_frame, 
            text="支持格式: PNG  |  最大尺寸: 4096x4096px  |  最大文件: 50MB", 
            font=("微软雅黑", 8), 
            fg="#999"
        ).pack(side="left", padx=(2, 0))

        # ========== 分隔线 ==========
        separator = Frame(root, height=1, bg="#e0e0e0")
        separator.pack(pady=8, padx=10, fill="x")

        # ========== 生成选项区域 ==========
        options_title = Frame(root, width=500)
        options_title.pack(pady=(0, 3), padx=10, fill="x")
        Label(options_title, text="⚙️ 生成设置", font=("微软雅黑", 9, "bold")).pack(side="left")
        
        # 格式选择
        format_select_frame = Frame(root, width=500)
        format_select_frame.pack(pady=2, padx=10, fill="x")
        
        # ICO 复选框
        self.ico_cb = tk.Checkbutton(
            format_select_frame, 
            text="ICO (多尺寸图标文件)", 
            variable=self.gen_ico,
            font=("微软雅黑", 9),
            command=self.update_options
        )
        self.ico_cb.pack(side="left", padx=(5, 15))
        
        # PNG 复选框
        self.png_cb = tk.Checkbutton(
            format_select_frame, 
            text="PNG (多尺寸图标包)", 
            variable=self.gen_png,
            font=("微软雅黑", 9),
            command=self.update_options
        )
        self.png_cb.pack(side="left", padx=5)

        # ========== 尺寸预览区域 ==========
        preview_frame = Frame(root, width=500)
        preview_frame.pack(pady=5, padx=10, fill="x")
        
        # ICO尺寸预览
        self.ico_preview_frame = Frame(preview_frame)
        self.ico_preview_frame.pack(fill="x", pady=2)
        Label(self.ico_preview_frame, text="   ICO尺寸:", font=("微软雅黑", 8), fg="#0066cc", width=12, anchor="w").pack(side="left")
        self.ico_sizes_label = Label(self.ico_preview_frame, text="", font=("微软雅黑", 7), fg="#888", anchor="w")
        self.ico_sizes_label.pack(side="left", fill="x", expand=True)
        
        # PNG尺寸预览
        self.png_preview_frame = Frame(preview_frame)
        self.png_preview_frame.pack(fill="x", pady=2)
        Label(self.png_preview_frame, text="   PNG尺寸:", font=("微软雅黑", 8), fg="#0066cc", width=12, anchor="w").pack(side="left")
        self.png_sizes_label = Label(self.png_preview_frame, text="", font=("微软雅黑", 8), fg="#888", anchor="w")
        self.png_sizes_label.pack(side="left", fill="x", expand=True)
        
        # 更新尺寸预览
        self.update_size_preview()

        # ========== 输出目录选择 ==========
        out_frame = Frame(root, width=500)
        out_frame.pack(pady=(8, 5), padx=10, fill="x")
        Label(out_frame, text="💾 保存目录：", font=("微软雅黑", 9, "bold")).pack(side="left")
        Label(out_frame, textvariable=self.output_path, font=("微软雅黑", 9), fg="#333").pack(side="left", padx=5, fill="x", expand=True)
        Button(out_frame, text="📁 更改", command=self.select_output_dir, font=("微软雅黑", 9), width=6).pack(side="right")

        # ========== 进度条 ==========
        self.progress_bar = Progressbar(root, length=480, mode="determinate", maximum=100)
        self.progress_bar.pack(pady=5, padx=10, fill="x")

        # ========== 底部状态栏 ==========
        status_frame = Frame(root, width=500, height=25, bd=1, relief="sunken")
        status_frame.pack(pady=5, padx=10, fill="x")
        Label(status_frame, textvariable=self.status_text, font=("微软雅黑", 8), fg="#555").pack(side="left", padx=5)

        # 存储当前选中的图片路径
        self.current_image_path = None
        self.is_generating = False

    def update_options(self):
        """更新复选框状态"""
        # 至少选中一个格式
        if not self.gen_ico.get() and not self.gen_png.get():
            self.gen_ico.set(True)
        self.update_size_preview()

    def update_size_preview(self):
        """更新尺寸预览标签"""
        if self.gen_ico.get():
            sizes_text = ", ".join([f"{w}x{h}" for w, h in self.ico_sizes])
            self.ico_sizes_label.config(text=sizes_text)
            self.ico_preview_frame.pack(fill="x", pady=2)
        else:
            self.ico_preview_frame.pack_forget()
        
        if self.gen_png.get():
            sizes_text = ", ".join([f"{w}x{h}" for w, h in self.png_sizes])
            self.png_sizes_label.config(text=sizes_text)
            self.png_preview_frame.pack(fill="x", pady=2)
        else:
            self.png_preview_frame.pack_forget()

    # ========== 验证文件格式和尺寸 ==========
    def validate_image(self, file_path):
        """验证图片文件是否合规"""
        try:
            # 检查文件扩展名
            if not file_path.lower().endswith('.png'):
                messagebox.showwarning("格式错误", 
                    f"❌ 不支持的文件格式！\n\n"
                    f"当前文件: {os.path.basename(file_path)}\n"
                    f"请选择 PNG 格式的图片文件。")
                return False, "格式错误"
            
            # 检查文件大小
            file_size = os.path.getsize(file_path)
            if file_size > self.MAX_FILE_SIZE:
                size_mb = file_size / (1024 * 1024)
                max_mb = self.MAX_FILE_SIZE / (1024 * 1024)
                messagebox.showwarning("文件过大", 
                    f"❌ 文件大小超出限制！\n\n"
                    f"当前文件大小: {size_mb:.1f} MB\n"
                    f"最大允许: {max_mb:.0f} MB\n"
                    f"请使用更小的图片文件。")
                return False, "文件过大"
            
            # 检查图片尺寸
            with Image.open(file_path) as img:
                width, height = img.size
                
                if width <= 0 or height <= 0:
                    messagebox.showwarning("无效图片", 
                        f"❌ 无效的图片文件！\n\n"
                        f"图片尺寸异常: {width}x{height}")
                    return False, "无效尺寸"
                
                if width > self.MAX_SIZE or height > self.MAX_SIZE:
                    messagebox.showwarning("尺寸超限", 
                        f"❌ 图片尺寸超出限制！\n\n"
                        f"当前尺寸: {width}x{height} px\n"
                        f"最大支持: {self.MAX_SIZE}x{self.MAX_SIZE} px\n"
                        f"请使用更小的图片或先进行缩放。")
                    return False, "尺寸超限"
                
                if width < 16 or height < 16:
                    messagebox.showwarning("尺寸过小", 
                        f"❌ 图片尺寸过小！\n\n"
                        f"当前尺寸: {width}x{height} px\n"
                        f"最小要求: 16x16 px\n"
                        f"请使用更大的图片。")
                    return False, "尺寸过小"
                
            return True, "验证通过"
            
        except Exception as e:
            messagebox.showerror("验证失败", 
                f"❌ 无法读取图片文件！\n\n"
                f"错误信息: {str(e)}\n"
                f"请确保文件是有效的 PNG 图片。")
            return False, "验证失败"

    # ========== 点击选择文件 ==========
    def click_open_file(self, event=None):
        """点击选择PNG图片"""
        if self.is_generating:
            messagebox.showwarning("提示", "正在生成图标文件，请稍候...")
            return
            
        file_path = filedialog.askopenfilename(
            title="选择PNG图片",
            filetypes=[("PNG图片", "*.png"), ("所有文件", "*.*")]
        )
        if file_path:
            self.process_image(file_path)

    # ========== 选择输出目录 ==========
    def select_output_dir(self):
        """选择输出目录"""
        folder = filedialog.askdirectory(title="选择保存目录")
        if folder:
            self.output_path.set(folder)
            self.status_text.set(f"📁 保存目录: {folder}")

    # ========== 拖拽文件事件 ==========
    def on_file_drop(self, event):
        """拖拽文件触发"""
        if self.is_generating:
            messagebox.showwarning("提示", "正在生成图标文件，请稍候...")
            return
            
        file_paths = self.root.tk.splitlist(event.data)
        if not file_paths:
            return
        
        file_path = file_paths[0]
        
        if os.path.isdir(file_path):
            messagebox.showwarning("提示", "请拖拽PNG图片文件，而不是文件夹！")
            return
        
        self.process_image(file_path)

    # ========== 处理图片（自动生成） ==========
    def process_image(self, file_path):
        """处理图片并自动生成图标"""
        if self.is_generating:
            return
        
        # 验证文件
        is_valid, message = self.validate_image(file_path)
        if not is_valid:
            self.status_text.set(f"❌ {message}: {os.path.basename(file_path)}")
            return

        self.current_image_path = file_path
        self.input_path.set(os.path.basename(file_path))
        
        # 生成状态提示
        formats = []
        if self.gen_ico.get():
            formats.append("ICO")
        if self.gen_png.get():
            formats.append("PNG")
        
        self.status_text.set(f"⏳ 正在生成: {'+'.join(formats)} 多尺寸图标...")
        self.progress_bar["value"] = 0
        self.is_generating = True
        self.root.update()

        # 使用线程处理
        threading.Thread(target=self.generate_icons_thread, daemon=True).start()

    def generate_icons_thread(self):
        """在子线程中生成图标"""
        generated_files = []
        
        try:
            # 打开原始图片
            img = Image.open(self.current_image_path)
            
            # 确保是RGBA模式
            if img.mode != 'RGBA':
                img = img.convert('RGBA')

            # 如果是非正方形，裁剪为正方形
            if img.width != img.height:
                min_dim = min(img.width, img.height)
                left = (img.width - min_dim) // 2
                top = (img.height - min_dim) // 2
                img = img.crop((left, top, left + min_dim, top + min_dim))

            # 生成输出基础名称
            base_name = os.path.splitext(os.path.basename(self.current_image_path))[0]
            output_dir = self.output_path.get()
            
            # 计算总任务数
            total_tasks = 0
            if self.gen_ico.get():
                total_tasks += len(self.ico_sizes) + 1  # +1 for saving
            if self.gen_png.get():
                total_tasks += len(self.png_sizes) + 1  # +1 for saving
            
            task_count = 0
            
            # ===== 生成 ICO =====
            if self.gen_ico.get():
                self.root.after(0, lambda: self.status_text.set("⏳ 生成 ICO (多尺寸)..."))
                
                icons = []
                
                for i, size in enumerate(self.ico_sizes):
                    task_count += 1
                    progress = int((task_count / total_tasks) * 90)
                    self.root.after(0, lambda p=progress, s=size, idx=i: self.update_progress(p, f"ICO {s[0]}x{s[1]}", idx+1, len(self.ico_sizes)))
                    
                    resized = img.resize(size, Image.Resampling.LANCZOS)
                    icons.append(resized)

                # 保存ICO
                task_count += 1
                progress = int((task_count / total_tasks) * 90)
                self.root.after(0, lambda p=progress: self.update_progress(p, "保存 ICO", 0, 0))
                
                ico_file = os.path.join(output_dir, f"{base_name}.ico")
                counter = 1
                while os.path.exists(ico_file):
                    ico_file = os.path.join(output_dir, f"{base_name}_{counter}.ico")
                    counter += 1

                icons[0].save(
                    ico_file,
                    format="ICO",
                    sizes=self.ico_sizes,
                    append_images=icons[1:]
                )
                
                generated_files.append(("ICO", ico_file, self.ico_sizes))

            # ===== 生成 PNG (多尺寸) =====
            if self.gen_png.get():
                self.root.after(0, lambda: self.status_text.set("⏳ 生成 PNG (多尺寸)..."))
                
                # 创建PNG输出文件夹
                png_dir = os.path.join(output_dir, f"{base_name}_png_icons")
                counter = 1
                while os.path.exists(png_dir):
                    png_dir = os.path.join(output_dir, f"{base_name}_png_icons_{counter}")
                    counter += 1
                
                os.makedirs(png_dir, exist_ok=True)
                
                png_files = []
                
                for i, size in enumerate(self.png_sizes):
                    task_count += 1
                    progress = int((task_count / total_tasks) * 90)
                    self.root.after(0, lambda p=progress, s=size, idx=i: self.update_progress(p, f"PNG {s[0]}x{s[1]}", idx+1, len(self.png_sizes)))
                    
                    resized = img.resize(size, Image.Resampling.LANCZOS)
                    
                    # PNG文件名
                    png_file = os.path.join(png_dir, f"{size[0]}x{size[1]}.png")
                    resized.save(png_file, format="PNG", optimize=True)
                    png_files.append(png_file)

                generated_files.append(("PNG", png_dir, self.png_sizes))

            # 完成
            self.root.after(0, lambda: self.on_generation_complete(generated_files, base_name))

        except MemoryError:
            self.root.after(0, lambda: self.on_generation_error(
                "内存不足！\n\n图片尺寸过大，无法处理。\n请使用更小的图片或先进行缩放。"
            ))
        except Exception as e:
            self.root.after(0, lambda: self.on_generation_error(f"生成失败：\n{str(e)}"))

    def update_progress(self, progress, status, index, total):
        """更新进度条和状态"""
        self.progress_bar["value"] = progress
        if total > 0:
            self.status_text.set(f"⏳ {status} ({index}/{total})")
        else:
            self.status_text.set(f"⏳ {status}...")
        self.root.update_idletasks()

    def on_generation_complete(self, generated_files, base_name):
        """生成完成回调"""
        self.progress_bar["value"] = 100
        
        # 构建成功消息
        msg_title = "✅ 生成完成"
        msg_text = f"图标生成成功！\n\n"
        msg_text += f"📁 保存位置: {self.output_path.get()}\n\n"
        
        for file_type, file_path, sizes in generated_files:
            if file_type == "ICO":
                msg_text += f"📦 ICO: {os.path.basename(file_path)}\n"
                msg_text += f"   包含尺寸: {len(sizes)}种 (16x16 ~ 256x256)\n\n"
            else:
                msg_text += f"📦 PNG: {os.path.basename(file_path)}/\n"
                msg_text += f"   包含尺寸: {len(sizes)}种\n"
                sizes_str = ", ".join([f"{w}x{h}" for w, h in sizes[:4]])
                if len(sizes) > 4:
                    sizes_str += f" ... 等{len(sizes)}种"
                msg_text += f"   ({sizes_str})\n\n"
        
        msg_text += "是否立即打开保存目录？"
        
        self.status_text.set(f"✅ 已生成 ICO + PNG 多尺寸图标包")
        self.is_generating = False
        
        # 清理内存
        import gc
        gc.collect()

        result = messagebox.askyesno(msg_title, msg_text)
        
        if result:
            self.open_output_folder()

    def on_generation_error(self, error_msg):
        """生成错误回调"""
        messagebox.showerror("错误", error_msg)
        self.status_text.set("❌ 生成失败")
        self.progress_bar["value"] = 0
        self.is_generating = False
        
        import gc
        gc.collect()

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
    try:
        from ctypes import windll
        windll.shcore.SetProcessDpiAwareness(1)
    except:
        pass
        
    window = TkinterDnD.Tk()
    app = ICOGenerator(window)
    window.mainloop()