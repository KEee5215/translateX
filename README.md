# 悬浮翻译助手

![Python](https://img.shields.io/badge/Python-3.6%2B-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)

一个基于Python的桌面悬浮翻译应用，使用百度翻译API提供快速便捷的翻译服务。

![Screenshot](https://via.placeholder.com/800x400?text=Translation+App+Screenshot)

## 功能特点

- **悬浮图标** - 系统托盘显示悬浮图标，方便随时访问
- **快速启动** - 双击快捷方式即可启动，界面自动显示
- **即时翻译** - 支持回车键和点击按钮两种触发方式
- **异步处理** - 使用多线程处理网络请求，界面流畅不卡顿
- **错误处理** - 完善的异常处理机制，网络异常时友好提示
- **响应速度** - 翻译请求响应时间控制在3秒内
- **结果展示** - 清晰易读的翻译结果展示
- **窗口拖动** - 支持拖动窗口到任意位置

## 环境要求

- Python 3.6+
- Windows 10及以上操作系统
- 网络连接

## 安装

### 1. 克隆仓库

```bash
git clone https://github.com/KEee5215/floating-translator.git
cd floating-translator
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

或手动安装：

```bash
pip install requests pystray Pillow
```

### 3. 创建快捷方式

Windows系统会自动创建桌面快捷方式，或手动运行：

```bash
python floating_translator_tk.py
```

## 快速开始

### 方法一：使用快捷方式（推荐）

1. 双击桌面上的 `悬浮翻译助手` 快捷方式
2. 翻译界面会自动显示
3. 在输入框中输入要翻译的文本
4. 按下回车键或点击"翻译"按钮
5. 查看翻译结果

### 方法二：直接运行

```bash
cd E:\studyText\前端\translateX
python floating_translator_tk.py
```

## 使用说明

### 基本操作

| 操作     | 说明                             |
| -------- | -------------------------------- |
| 启动应用 | 双击桌面快捷方式                 |
| 显示界面 | 点击系统托盘图标                 |
| 隐藏界面 | 右键点击托盘图标，选择"显示界面" |
| 输入文本 | 在输入框中输入要翻译的内容       |
| 触发翻译 | 按下回车键或点击"翻译"按钮       |
| 拖动窗口 | 按住鼠标左键拖动窗口             |
| 退出应用 | 右键点击托盘图标，选择"退出"     |

### 翻译功能

- 支持中英文互译
- 返回多个翻译选项
- 显示词性标注和详细解释
- 实时网络请求处理

## 项目结构

```
translateX/
├── floating_translator_tk.py    # 主程序文件
├── 启动翻译助手.bat              # 启动脚本
├── 3-破解百度翻译.py            # 原始爬虫代码
├── README.md                    # 项目说明文档
└── .trae/                      # 开发规范文档
    └── specs/
        └── floating-translator/
            ├── spec.md           # 产品需求文档
            ├── tasks.md          # 实现计划
            └── checklist.md      # 验证清单
```

## 技术栈

- **后端**: Python 3.6+
- **网络请求**: requests
- **桌面应用**: Tkinter
- **系统托盘**: pystray
- **图像处理**: Pillow (PIL)
- **异步处理**: threading

## 开发

### 环境设置

```bash
# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 安装开发依赖
pip install -r requirements.txt
```

### 运行测试

```bash
python -m pytest tests/
```

### 代码规范

项目使用Spec Mode开发，包含完整的需求文档、实现计划和验证清单。

- **产品需求文档**: `.trae/specs/floating-translator/spec.md`
- **实现计划**: `.trae/specs/floating-translator/tasks.md`
- **验证清单**: `.trae/specs/floating-translator/checklist.md`

## 常见问题

### Q: 快捷方式无法启动？

A: 确保Python已正确安装，并安装了所需依赖包。检查Python环境变量是否正确配置。

### Q: 翻译失败？

A: 检查网络连接，确保能访问百度翻译服务。如果问题持续存在，可能是API接口变更。

### Q: 界面卡顿？

A: 应用已使用多线程处理，如仍有卡顿，请检查系统资源占用或网络连接。

### Q: 如何关闭应用？

A: 右键点击系统托盘图标，选择"退出"选项。

### Q: 支持其他翻译服务吗？

A: 目前仅支持百度翻译API，如需支持其他服务，可以修改`translate_worker`方法。

## 贡献

欢迎贡献代码、报告问题或提出改进建议！

### 贡献流程

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

### 开发规范

- 遵循PEP 8代码风格
- 添加适当的注释和文档
- 确保所有测试通过
- 更新相关文档

## 路线图

- [ ] 支持更多翻译服务（Google翻译、有道翻译等）
- [ ] 添加历史记录功能
- [ ] 支持离线翻译
- [ ] 添加语音输入和输出
- [ ] 支持更多语言对
- [ ] 添加界面主题切换
- [ ] 支持快捷键自定义
- [ ] 添加翻译结果导出功能

## 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 联系方式

- 项目主页: [https://github.com/KEee5215/floating-translator](https://github.com/KEee5215/floating-translator)
- 问题反馈: [https://github.com/KEee5215/floating-translator/issues](https://github.com/KEee5215/floating-translator/issues)
- 邮箱: keee5215@qq.com

## 致谢

- [百度翻译](https://fanyi.baidu.com/) - 提供翻译API服务
- [Python](https://www.python.org/) - 强大的编程语言
- [Tkinter](https://docs.python.org/3/library/tkinter.html) - Python标准GUI库
- [pystray](https://github.com/moses-palmer/pystray) - 系统托盘库

## 更新日志

### [1.0.0] - 2026-03-16

#### 新增

- 初始版本发布
- 实现基础翻译功能
- 添加悬浮图标和界面
- 支持窗口拖动功能
- 完善错误处理机制
- 优化用户体验

#### 修复

- 修复启动时界面不自动显示的问题
- 修复界面自动隐藏的问题
- 优化网络请求超时处理

---

**注意**: 本项目仅供学习和个人使用，请勿用于商业用途。
