# developer Note



## 准备环境

### Step 1. 更新Ubuntu中的package

> sudo apt update

sudo: 以管理者权限执行以下代码（首次执行时需要输入密码）

apt: Ubuntu中用于管理package的工具

update: 查看所有可更新的package，但并未执行安装

> sudo apt install -y curl

apt install: 通过安装工具进行安装

-y: 执行过程中所有的安装确认对话，都自动回答Yes

curl: 从指定的URL中获取安装文件，如果省略系统会自动寻找



### Step 2. 安装nvm

> curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.6/install.sh | bash

-o-: -o为--output的简写，将取得安装包保存到指定的文件中。而最后的-是一个占位符，将其输出给终端上，而不是保存在本地

| bash: |（Pipe）是Linux标志的符号，将前一个命令的输出直接变成后一个命令的输入。bash是解释器，执行前面的所有命令

nvm: nvm是Node Version Manager的缩写，是用于管理和切换当前设备上的Node版本的工具。而Node是JavaScript的运行环境（Runtime）



### Step 3. 加载并应用

> source ~/.bashrc

source: 在当前的Shell环境中，重新读取并执行指定文件

~/.bashrc: 在当前的home directory下刷新配置，确保新添加的内容加入到当前的系统中



### Step 4. 安装Node.js的最新版

> nvm install --lts

nvm: 调用刚刚安装好的版本管理工具

install -lts: 安装当前最新最稳定的）版本的Node.js，lts意为Long-Term Support 长期支持版



### Step 5. 确认Node.js的版本

> node --version
>
> npm --version

npm: Node Package Manager，Node.js下管理Package的工具

