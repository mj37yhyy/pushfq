# 📦 安装指南

## 系统要求

- **操作系统**：Windows 10/11、macOS、Linux
- **Python**：3.8 或更高版本
- **网络**：需要联网下载依赖和浏览器

## Windows 用户（推荐）

### 方法一：一键安装（最简单）

1. **双击运行 `setup.bat`**
   - 会自动创建虚拟环境
   - 自动安装所有依赖
   - 自动安装 Playwright 浏览器

2. **双击运行 `start.bat`**
   - 启动程序
   - 浏览器会自动打开

### 方法二：手动安装

打开 PowerShell 或命令提示符：

```bash
# 1. 创建虚拟环境
python -m venv venv

# 2. 激活虚拟环境
venv\Scripts\activate

# 3. 安装依赖
pip install -r requirements.txt

# 4. 安装 Playwright 浏览器
playwright install chromium

# 5. 启动程序
streamlit run app.py
```

## macOS/Linux 用户

打开终端：

```bash
# 1. 创建虚拟环境
python3 -m venv venv

# 2. 激活虚拟环境
source venv/bin/activate

# 3. 安装依赖
pip install -r requirements.txt

# 4. 安装 Playwright 浏览器
playwright install chromium

# 5. 启动程序
streamlit run app.py
```

## 验证安装

安装完成后，在浏览器中应该会自动打开：

```
http://localhost:8501
```

如果看到「🍅 番茄小说批量发布工具」页面，说明安装成功！

## 常见问题

### Q1: Python 命令不存在？

**Windows**：
- 确保已安装 Python：https://www.python.org/downloads/
- 安装时勾选「Add Python to PATH」

**macOS**：
```bash
# 安装 Homebrew（如果没有）
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 安装 Python
brew install python
```

**Linux (Ubuntu/Debian)**：
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

### Q2: pip 安装很慢？

使用国内镜像源：

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Q3: Playwright 安装失败？

手动指定浏览器路径：

```bash
# 先查看安装位置
playwright install chromium --dry-run

# 如果失败，尝试
playwright install --with-deps chromium
```

### Q4: 端口 8501 被占用？

修改端口启动：

```bash
streamlit run app.py --server.port 8502
```

### Q5: 虚拟环境激活失败（Windows）？

如果遇到权限错误，以管理员身份运行 PowerShell：

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 卸载

删除整个项目文件夹即可，不会留下任何系统文件。

如果想保留代码但删除虚拟环境：

```bash
# Windows
rmdir /s venv

# macOS/Linux
rm -rf venv
```

## 下次使用

安装完成后，以后每次使用只需：

**Windows**：
- 双击 `start.bat`

**macOS/Linux**：
```bash
source venv/bin/activate
streamlit run app.py
```

## 需要帮助？

- 查看 `README.md` 了解使用方法
- 检查控制台错误信息
- 确保网络连接稳定
