# developer note



## Step 1. 在Ubuntu中安装git

> sudo apt update
>
> sudo apt install git -y



## Step 2. 配置提交代码时所需的用户名和邮箱

> git config --global user.name "user_name"
>
> git config --global user.email "user@example.com"

配置好信息可以随时通过以下命令查看

> git config --list



## Step 3: 配置SSH密钥

> ssh-keygen -t ed25519 -C "user@example.com"

生成SSH密钥。github并不使用一般的账号&密码进行身份验证

> cat ~/.shh/id_ed25519.pub

显示生成的密钥，将其复制粘贴至Github的setting -> SSH and GPG keys -> New SSH key



## Step 4. 推送文件至Repository

在本地Ubuntu中，逐行输入以下内容

> cd ~/path
>
> git init
>
> git branch -M main
>
> git add .
>
> git commit -m "message"
>
> git remote add origin git@githun.com:user_name/repository_name.git
>
> git push -u origin main

如果是全新的repository，此处的命令并不能自动创建新的repository，需要在Github页面中手动创建repository之后才能push到该目录中