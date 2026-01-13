# 🍅 番茄小说批量发布工具

一个简单实用的本地工具，用于批量发布章节到番茄小说作者后台。

## ✨ 功能特点

- ✅ 支持上传多个 docx 文件
- ✅ 自动识别章节（支持「第 X 章」格式拆分）
- ✅ 灵活配置发布时间（多时间点、跨天自动顺延）
- ✅ 可视化发布计划预览
- ✅ 自动化浏览器操作（Playwright）
- ✅ 发布前人工确认，安全可控

## 📦 安装步骤

### 1. 创建虚拟环境

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 安装 Playwright 浏览器

```bash
playwright install chromium
```

## 🚀 使用方法

### 1. 启动程序

```bash
streamlit run app.py
```

程序会自动在浏览器中打开 `http://localhost:8501`

### 2. 上传文件

- 点击「浏览文件」上传一个或多个 docx 文件
- 点击「解析文件」按钮

### 3. 配置发布时间

- 选择起始发布日期
- 选择每日发布时间点（可多选，如 07:00、19:00）
- 查看发布计划预览

### 4. 开始发布

- 点击「开始发布」按钮
- 在自动打开的浏览器中**手动登录**番茄作者后台
- 程序会自动逐章发布
- 每章发布前会暂停，在**控制台**按回车键确认

## 📄 docx 文件格式要求

### 方式一：单文件单章节

文件名会作为章节标题，整个文档内容作为正文。

### 方式二：单文件多章节

在文档中使用「第 X 章」格式的标题，程序会自动拆分：

```
第一章 标题名称
正文内容...

第二章 另一个标题
正文内容...
```

支持的章节标题格式：
- `第一章`、`第二章`（中文数字）
- `第1章`、`第2章`（阿拉伯数字）
- `第 1 章`（带空格）

## 📁 项目结构

```
tomato_publisher/
├── app.py                 # Streamlit 主程序
├── core/
│   ├── __init__.py
│   ├── models.py          # 数据模型
│   ├── parse_docx.py      # docx 解析
│   ├── schedule.py        # 发布时间调度
│   └── browser.py         # Playwright 自动化
├── requirements.txt       # 依赖列表
└── README.md             # 说明文档
```

## ⚠️ 注意事项

1. **需要手动登录**：程序不会自动登录，需要你在浏览器中手动输入账号密码
2. **发布前确认**：每章发布前会暂停，请在控制台按回车确认
3. **网络稳定**：确保网络连接稳定，避免发布中断
4. **仅供学习**：本工具仅供个人学习使用，请遵守平台规则

## 🛠️ 技术栈

- **Python 3.8+**
- **Streamlit** - Web UI 框架
- **Playwright** - 浏览器自动化
- **python-docx** - docx 文件解析

## 📝 常见问题

### Q: 浏览器没有自动打开？
A: 检查 Playwright 是否正确安装：`playwright install chromium`

### Q: 登录后程序没有继续？
A: 确保登录成功后页面显示「作品管理」等关键词

### Q: 发布失败怎么办？
A: 检查控制台错误信息，可能是页面元素变化，需要更新 `browser.py` 中的选择器

### Q: 如何修改选择器？
A: 编辑 `core/browser.py` 中的 `SELECTORS` 字典

## 📄 许可证

MIT License - 仅供学习交流使用
