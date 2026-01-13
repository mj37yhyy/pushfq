# ⚡ 快速开始

## 5 分钟上手指南

### 1️⃣ 安装（仅首次）

**Windows 用户**：
```bash
双击运行 setup.bat
```

**Mac/Linux 用户**：
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

### 2️⃣ 启动

**Windows**：
```bash
双击运行 start.bat
```

**Mac/Linux**：
```bash
source venv/bin/activate
streamlit run app.py
```

### 3️⃣ 使用

1. **上传文件** → 选择 `.docx` 文件 → 点击「解析文件」
2. **配置时间** → 选择起始日期 + 发布时间点
3. **开始发布** → 点击按钮 → 手动登录 → 按回车确认

### 4️⃣ 完成

看到「🎉 全部完成」即可！

---

## 📄 docx 文件格式

### 方式一：一个文件一章

```
文件名：第1章.docx
内容：正文内容...
```

### 方式二：一个文件多章

```
文件名：合集.docx
内容：
  第一章 标题
  正文...
  
  第二章 标题
  正文...
```

---

## ⏰ 发布时间示例

**每天 2 章**（推荐）：
- 时间点：`07:00`、`19:00`
- 10 章需要 5 天

**每天 3 章**（快速）：
- 时间点：`07:00`、`12:00`、`19:00`
- 10 章需要 4 天

**每天 1 章**（稳定）：
- 时间点：`08:00`
- 10 章需要 10 天

---

## ❓ 常见问题

**Q: Python 命令不存在？**
A: 安装 Python → https://www.python.org/downloads/

**Q: 浏览器没打开？**
A: 运行 `playwright install chromium`

**Q: 解析失败？**
A: 检查文件是否为 `.docx` 格式

**Q: 发布失败？**
A: 检查网络连接和登录状态

---

## 📚 更多文档

- `README.md` - 项目说明
- `INSTALL.md` - 详细安装指南
- `USAGE.md` - 详细使用教程
- `PROJECT_OVERVIEW.md` - 技术架构

---

## 🎯 核心命令

```bash
# 安装
pip install -r requirements.txt
playwright install chromium

# 启动
streamlit run app.py

# 激活虚拟环境（Windows）
venv\Scripts\activate

# 激活虚拟环境（Mac/Linux）
source venv/bin/activate
```

---

**祝你使用愉快！** 🎉
