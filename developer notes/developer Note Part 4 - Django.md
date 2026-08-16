# developer note

Django(ジャンゴ)是一个python中用于开发web app后端的框架，提供后端的API



## Step 1. 安装Django

> python -m pip install django djangorestframework django-cors-headers

-m: 指定module的命令。通常情况下python pip install即可，但有时系统的环境变量（PATH）里没有把 `pip` 的路径配好，直接输入 `pip` 会提示 `command not found`，而加上-m几乎不会出错

django: 后端开发的核心，负责整个后端应用的地基。包括连接数据库（ORM）、处理用户登录认证、管理后台（Admin）、提供路由分发等。但并不是全部

djangorestframework: 简称为DRF，是连接Django和前端的工具。比如将Django处理好的数据库内容转换成前端能够使用的json文件，或将前端的json数据传递给django后端

django-cors-headers: cors意为cross origin resource sharing，因为前端与后端工作的端口不一样，前端在localhost:5173，而后端在localhost:8000，一般情况下不同端口间传送数据是被禁止的。所以该工具包用于提供前后端关联的许可配置



## Step 2. 创建Django的基础结构

> django-admin startproject config .

django-admin: 这是django自带的全局命令行管理工具

startproject: 用于创建初始化项目的命令

config: 后端中配置文件夹的名字，可以替换为core等，但config是最标准最常用的明明方式

.: 指定路径，在当前目录下创建上面的文件

> python manage.py migrate

manage.py: manage.py是刚刚startproject命令创建的文件，是与Django交互的总开关。在开发 Django 项目时用到的所有命令行指令（例如启动服务、数据库迁移、创建管理员等），都是通过运行 `python manage.py <子命令>` 来执行的。**manage.py中的内容几乎永远都不需要手动修改**

migrate: 将以python语句定义的Class，翻译成SQL能够理解SQL语言，并且自动创建初始的SQL表格文件db.sqlite3



## Step 3. 创建Superuser

> python manage.py createsuperuser

createsuperuser: 该命令用于创建一个在Django中拥有最高权限的管理员账号，可以用这个账号登录 Django 自带的**后台管理系统（Django Admin）**，对数据库里的所有数据进行图像UI下的管理



## Step 4. 创建App

> python manage.py startapp accounts

startapp: 该命令用于创建在后端实现某项功能的模块。Django的开发思想是模块化，web app该实现的每一项功能都分开保存，保持清晰的结构，以便后续的维护。运行后会产生基础的空白框架

accounts: 创建的app的命名，可以替换为account_manager之类的其他名称



## Step 5. 在配置文件中添加App

在创建新app之后，需要在django的全局配置中添加该app，django并不会自动识别

打开 `config/settings.py`，在INSTALLED_APP中添加

> INSTALLED_APPS = [
>
>   'django.contrib.admin',
>
>   'django.contrib.auth',
>
>   'django.contrib.contenttypes',
>
>   'django.contrib.sessions',
>
>   'django.contrib.messages',
>
>   'django.contrib.staticfiles',
>
> 
>
>   'rest_framework',
>
>   'corsheader',
>
> 
>
>   'accounts'
>
> ]

前面的文件都是django自动生成的基础内容

中间的是最初安装的工具包

下面的是自行开发的内容，可以随时添加或禁用功能。从此处移除某项app，会使Django不在读取它，而不是真正的删除其中的内容和储存的数据



