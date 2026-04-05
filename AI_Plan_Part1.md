好的，以下是你学习计划中**第一阶段（环境准备）** 的详细操作指南。请按照步骤逐一完成，每完成一项可以打个勾。

---

## 🧰 第一阶段：环境准备（详细实操版）

> **预计耗时**：1小时以内  
> **目标**：在电脑上安装好Python、Trae、Git，并配置好基础的开发环境和GitHub关联。

---

### ✅ 步骤1：安装 Python

1. **下载Python安装包**
   - 打开浏览器，访问 Python 官网：https://www.python.org/downloads/
   - 点击黄色的 **Download Python 3.12.x** 按钮（x 是最新版本号，如 3.12.4）
   - 等待下载完成（文件约25-30MB）

2. **安装Python**
   - 双击下载的安装包（例如 `python-3.12.4-amd64.exe`）
   - **关键步骤**：在安装窗口底部，**务必勾选** `Add Python to PATH`（添加到环境变量）
   - 然后点击 `Install Now`（默认安装路径即可）
   - 等待安装进度条走完，点击 `Close` 关闭

3. **验证安装**
   - 按键盘 `Win + R`，输入 `cmd` 并回车，打开命令提示符
   - 在黑窗口中输入以下命令并回车：
     ```cmd
     python --version
     ```
   - 如果显示 `Python 3.12.x`（例如 `Python 3.12.4`），说明安装成功
   - 再输入：
     ```cmd
     pip --version
     ```
   - 如果显示 `pip 24.x from ...`，说明包管理工具也正常

> **常见问题**：如果提示“python 不是内部或外部命令”，说明没有勾选 `Add Python to PATH`。可以重新运行安装程序，选择 `Modify`，然后勾选 `Add Python to environment variables` 完成修复。

---

### ✅ 步骤2：安装 Trae

Trae 是一款支持 AI 辅助编程的编辑器，我们将用它来写代码、运行和调试。

1. **下载 Trae**
   - 访问 Trae 官网：https://trae.ai
   - 点击首页的 **Download for Windows** 按钮
   - 等待下载完成（文件约200-300MB）

2. **安装 Trae**
   - 双击下载的安装包（例如 `Trae Setup x.x.x.exe`）
   - 按提示点击 `下一步`，可以保持默认安装路径
   - 安装完成后，勾选 `启动 Trae`，点击 `完成`

3. **首次启动配置**
   - 打开 Trae 后，可能会提示登录。点击 **Sign in with GitHub**
   - 浏览器会弹出 GitHub 授权页面，登录你的 GitHub 账号（如果没有账号，需要先注册：https://github.com/join）
   - 点击 `Authorize Trae` 授权
   - 回到 Trae，界面显示已登录状态

4. **验证 Trae 的 Python 环境**
   - 在 Trae 中按 `Ctrl + Shift + P`（或点击菜单栏 `查看` → `命令面板`）
   - 输入 `Python: Select Interpreter`，选择你刚才安装的 Python 3.12（路径类似 `C:\Users\你的用户名\AppData\Local\Programs\Python\Python312\python.exe`）
   - 如果没有出现，可以关闭 Trae 重新打开

---

### ✅ 步骤3：安装 Git

Git 是版本管理工具，用于将你的代码保存到 GitHub 上，以后找工作就是你的“代码作品集”。

1. **下载 Git**
   - 访问 Git 官网：https://git-scm.com/downloads
   - 会自动识别 Windows 版本，点击下载（约50MB）

2. **安装 Git**
   - 双击安装包，一路点击 `Next`（保持默认选项即可）
   - 在 `Select Components` 页面，建议勾选 `Git Bash Here` 和 `Git GUI Here`（默认已勾选）
   - 在 `Choosing the default editor` 页面，可以选择 `Use the Nano editor` 或保持默认的 Vim（新手推荐选 Nano）
   - 其余全部保持默认，点击 `Install` 安装
   - 安装完成后，取消勾选 `View Release Notes`，点击 `Finish`

3. **验证安装**
   - 再次打开命令提示符（cmd），输入：
     ```cmd
     git --version
     ```
   - 如果显示 `git version 2.x.x`，说明安装成功

4. **配置 Git 用户信息（重要）**
   - 在命令提示符中，依次输入以下两行（替换成你自己的 GitHub 用户名和邮箱）：
     ```cmd
     git config --global user.name "你的GitHub用户名"
     git config --global user.email "你的GitHub注册邮箱"
     ```
   - 验证配置：
     ```cmd
     git config --global --list
     ```
   - 应该能看到 user.name 和 user.email 显示正确

---

### ✅ 步骤4：在 Trae 中初始化学习文件夹

1. **创建学习根目录**
   - 在电脑的 `D盘`（或其他非C盘位置）新建一个文件夹，命名为 `PythonLearning`
   - 路径示例：`D:\PythonLearning`

2. **用 Trae 打开该文件夹**
   - 打开 Trae，点击左侧活动栏的“资源管理器”图标（或按 `Ctrl+Shift+E`）
   - 点击 `打开文件夹`，选择 `D:\PythonLearning`，点击 `选择文件夹`
   - 如果提示信任作者，选择 `是`

3. **初始化 Git 仓库**
   - 在 Trae 左侧活动栏，点击“源代码管理”图标（或按 `Ctrl+Shift+G`）
   - 点击 `初始化仓库` 按钮
   - 在弹出的提示框中，选择 `D:\PythonLearning` 作为仓库根目录
   - 初始化成功后，左下角会显示一个分支名称（默认 `main` 或 `master`）

4. **创建第一个文件并测试提交**
   - 在资源管理器区域，右键空白处，选择 `新建文件`，命名为 `hello.py`
   - 在编辑器中输入：
     ```python
     print("Hello, Python!")
     ```
   - 按 `Ctrl+S` 保存
   - 切换到“源代码管理”面板，你会看到 `hello.py` 出现在“更改”列表中
   - 在消息框中输入 `第一次提交`，然后点击 `提交` 按钮（对勾图标）
   - 再点击 `同步更改` 或 `推送到`，按照提示关联你的 GitHub 账号，选择一个仓库（可以新建一个名为 `PythonLearning` 的仓库）
   - 推送成功后，可以去 GitHub 网站上查看你的仓库，里面应该有 `hello.py` 文件

---

### ✅ 步骤5：运行第一个 Python 程序

1. **在 Trae 中运行**
   - 确保 `hello.py` 文件已打开
   - 点击右上角的“运行”图标（▶️ 三角形），或者按 `Ctrl+F5`
   - 下方会弹出“终端”面板，显示输出 `Hello, Python!`
   - 如果看到输出，说明一切正常

2. **也可以使用命令行运行**
   - 在 Trae 中按 `` Ctrl+` ``（反引号）打开终端
   - 输入 `python hello.py` 并回车
   - 同样会看到输出

---

### ✅ 步骤6：安装必要的 Python 包（可选，但建议）

为了后续学习，提前安装一些常用库：

- 在 Trae 的终端中，依次输入以下命令并回车：
  ```cmd
  pip install --upgrade pip
  pip install numpy pandas matplotlib
  pip install jupyter
  ```

这些包是数据分析和 AI 相关的，提前装好以后可以直接用。

---

## 📋 第一阶段完成检查清单

请确认以下项目全部完成：

- [ ] Python 3.12+ 已安装，`python --version` 正常
- [ ] `pip --version` 正常
- [ ] Trae 已安装，并成功登录 GitHub
- [ ] Trae 中已选择 Python 3.12 解释器
- [ ] Git 已安装，`git --version` 正常
- [ ] 配置了 `user.name` 和 `user.email`
- [ ] 在 D 盘（或其他位置）创建了 `PythonLearning` 文件夹
- [ ] Trae 打开了该文件夹，并初始化了 Git 仓库
- [ ] 创建 `hello.py` 并成功提交到 GitHub
- [ ] 成功运行 `hello.py`，输出 `Hello, Python!`
- [ ] （可选）安装了 numpy, pandas, matplotlib, jupyter

**当你完成以上所有步骤，第一阶段就圆满结束了！** 接下来可以进入第二阶段的 Python 语法学习。如果遇到任何问题，随时带着截图来找我。