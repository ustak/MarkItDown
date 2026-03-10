# Open MarkItDown (批量转换工具)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Open MarkItDown** 是一个基于微软开源项目 [MarkItDown](https://github.com/microsoft/markitdown) 的图形界面批量转换工具。它旨在为 Windows 用户提供一个简单易用的界面，以便将各种格式（如 PDF, Word, Excel, PowerPoint 等）轻松转换为 Markdown 格式。

## ✨ 功能特性

- **图形界面 (GUI)**: 无需记忆复杂的命令行参数。
- **批量转换**: 支持一次性添加多个文件进行处理。
- **图片保留**: 可选在转换后的 Markdown 中保留数据 URI 形式的图片。
- **即插即用**: 针对 Windows 环境优化的脚本，方便快速部署环境和启动。

## 🚀 快速开始

### 1. 初始化环境

双击运行 `scripts/1_init_env.bat`。该脚本会自动下载便携式 Python (如果不存在) 并安装必要的依赖项。

### 2. 启动程序

双击运行 `scripts/2_start_gui.bat` 即可打开图形界面。

## 🛠️ 技术实现

- **核心引擎**: [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **GUI 框架**: wxPython
- **脚本支持**: Batch 脚本自动化环境管理

## 🤝 参与贡献

我们欢迎任何形式的贡献！

- 提交 [Bug 报告](https://github.com/ustak/Open_MarkItDown/issues)
- 提交 Pull Request 以改进代码或增加功能

## 📜 鸣谢与版权申明

本项目是微软开源项目 [markitdown](https://github.com/microsoft/markitdown) 的衍生作品。

本项目的开发和发布遵循 MIT 许可证。

- 核心转换逻辑版权归 **Microsoft Corporation** 所有。
- GUI 界面及脚本封装版权归 **Kim** 所有。

有关详细信息，请参阅 [LICENSE](./LICENSE) 文件。
