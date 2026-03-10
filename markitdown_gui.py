import wx
import subprocess
import sys
import os
from pathlib import Path

class MarkItDownGUI(wx.Frame):
    def __init__(self):
        super().__init__(None, title="MarkItDown 批量转换工具", size=(600, 480)) # 适当增加了窗口高度
        
        # --- UI 优化：使用 Sizer 进行布局 ---
        panel = wx.Panel(self)
        main_sizer = wx.BoxSizer(wx.VERTICAL)

        # 1. 标题和作者行
        top_sizer = wx.BoxSizer(wx.HORIZONTAL)
        title_font = self.GetFont()
        title_font.SetPointSize(12)
        title_font.SetWeight(wx.FONTWEIGHT_BOLD)
        title_text = wx.StaticText(panel, label="MarkItDown 批量转换")
        title_text.SetFont(title_font)
        
        author_text = wx.StaticText(panel, label="作者：Kim")
        
        top_sizer.Add(title_text, 1, wx.ALIGN_CENTER_VERTICAL | wx.LEFT, 5)
        top_sizer.Add(author_text, 0, wx.ALIGN_CENTER_VERTICAL)
        main_sizer.Add(top_sizer, 0, wx.EXPAND | wx.ALL, 10)

        # 2. 输入文件区域
        input_box = wx.StaticBox(panel, label="输入文件")
        input_sizer = wx.StaticBoxSizer(input_box, wx.VERTICAL)
        
        self.input_list = wx.ListBox(panel, style=wx.LB_EXTENDED)
        input_sizer.Add(self.input_list, 1, wx.EXPAND | wx.ALL, 5)
        
        input_btn_sizer = wx.BoxSizer(wx.HORIZONTAL)
        self.add_btn = wx.Button(panel, label="添加文件")
        self.clear_btn = wx.Button(panel, label="清空列表")
        input_btn_sizer.AddStretchSpacer()
        input_btn_sizer.Add(self.add_btn, 0, wx.RIGHT, 5)
        input_btn_sizer.Add(self.clear_btn, 0)
        
        input_sizer.Add(input_btn_sizer, 0, wx.EXPAND | wx.ALL, 5)
        main_sizer.Add(input_sizer, 1, wx.EXPAND | wx.LEFT | wx.RIGHT, 10)

        # 3. 输出目录区域
        output_box = wx.StaticBox(panel, label="输出目录")
        output_sizer = wx.StaticBoxSizer(output_box, wx.HORIZONTAL)
        
        self.output_text = wx.TextCtrl(panel)
        self.output_btn = wx.Button(panel, label="浏览...")
        
        output_sizer.Add(self.output_text, 1, wx.ALIGN_CENTER_VERTICAL | wx.ALL, 5)
        output_sizer.Add(self.output_btn, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALL, 5)
        main_sizer.Add(output_sizer, 0, wx.EXPAND | wx.ALL, 10)

        # 4. 新增功能：转换选项区域
        options_box = wx.StaticBox(panel, label="转换选项")
        options_sizer = wx.StaticBoxSizer(options_box, wx.VERTICAL)
        
        self.keep_images_checkbox = wx.CheckBox(panel, label="保留图片 (在Markdown文件中)")
        self.keep_images_checkbox.SetValue(False) # 默认不勾选
        options_sizer.Add(self.keep_images_checkbox, 0, wx.ALL, 5)
        
        main_sizer.Add(options_sizer, 0, wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, 10)

        # 5. 转换按钮
        self.convert_btn = wx.Button(panel, label="开始批量转换")
        self.convert_btn.SetFont(title_font) # 使用加粗字体
        main_sizer.Add(self.convert_btn, 0, wx.EXPAND | wx.ALL, 10)
        
        # --- 绑定事件 (与原版逻辑相同) ---
        self.add_btn.Bind(wx.EVT_BUTTON, self.on_add_files)
        self.clear_btn.Bind(wx.EVT_BUTTON, self.on_clear_list)
        self.output_btn.Bind(wx.EVT_BUTTON, self.on_select_output)
        self.convert_btn.Bind(wx.EVT_BUTTON, self.on_convert)

        # --- 应用布局并显示窗口 ---
        panel.SetSizer(main_sizer)
        self.SetMinSize(self.GetSize()) # 设置窗口最小尺寸
        self.Centre()
        self.Show()

    def on_add_files(self, event):
        with wx.FileDialog(self, "选择输入文件", style=wx.FD_OPEN|wx.FD_FILE_MUST_EXIST|wx.FD_MULTIPLE) as dlg:
            if dlg.ShowModal() == wx.ID_OK:
                for path in dlg.GetPaths():
                    if path not in self.input_list.GetItems():
                        self.input_list.Append(path)

    def on_clear_list(self, event):
        self.input_list.Clear()

    def on_select_output(self, event):
        with wx.DirDialog(self, "选择输出目录") as dlg:
            if dlg.ShowModal() == wx.ID_OK:
                self.output_text.SetValue(dlg.GetPath())

    def on_convert(self, event):
        input_files = self.input_list.GetItems()
        output_dir = self.output_text.GetValue()

        if not input_files:
            wx.MessageBox("请至少添加一个输入文件！", "错误", wx.OK|wx.ICON_ERROR)
            return
        if not output_dir:
            wx.MessageBox("请选择输出目录！", "错误", wx.OK|wx.ICON_ERROR)
            return

        python_exe = os.path.join(os.path.dirname(__file__), "python311", "python.exe")
        success_count = 0
        failed_files = []

        # 获取是否保留图片的选项
        keep_images = self.keep_images_checkbox.IsChecked()

        with wx.ProgressDialog("转换进度", "正在转换文件...", maximum=len(input_files), parent=self,
                             style=wx.PD_APP_MODAL|wx.PD_AUTO_HIDE|wx.PD_CAN_ABORT) as progress:
            for i, input_file in enumerate(input_files):
                try:
                    base_name = os.path.splitext(os.path.basename(input_file))[0]
                    output_path = os.path.join(output_dir, f"{base_name}.md")
                    
                    cmd = [
                        python_exe,
                        "-m",
                        "markitdown",
                    ]

                    # 如果勾选了保留图片，则添加对应参数
                    if keep_images:
                        cmd.append("--keep-data-uris")

                    # 添加输入和输出文件路径
                    cmd.extend([input_file, "-o", output_path])
                    
                    # 运行转换命令，隐藏控制台窗口
                    subprocess.run(cmd, check=True, capture_output=True, text=True,
                                   creationflags=subprocess.CREATE_NO_WINDOW)
                    success_count += 1
                except Exception as e:
                    failed_files.append((input_file, str(e)))
                
                (keep_going, skip) = progress.Update(i+1, f"已完成 {i+1}/{len(input_files)}")
                if not keep_going:
                    break

        msg = f"转换完成！\n成功: {success_count}个\n失败: {len(failed_files)}个"
        if failed_files:
            msg += "\n\n失败文件:\n" + "\n".join([f"{f[0]}: {f[1]}" for f in failed_files])
        wx.MessageBox(msg, "转换结果", wx.OK|wx.ICON_INFORMATION)

if __name__ == "__main__":
    app = wx.App()
    MarkItDownGUI()
    app.MainLoop()