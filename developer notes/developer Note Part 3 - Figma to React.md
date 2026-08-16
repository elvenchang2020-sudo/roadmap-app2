# develop note

至此已经使用Figma创建了Mockup，但Mockup并不包含功能实装

接下来要通过Note.js来将其实现为真正的Web App Front End

这里使用的是React，目前主流的构建UI的Java库



### Step 1. 创建React

> mkdir ~/anime-viewing-log
>
> cd ~/anime-viewing-log
>
> npm create vite@latest . -- --template react-ts
>
> code .

npm create: 通过Node的Package Manager工具来创建对象

vite@latest: 调用最新版的Vite。Vite是一款前端构建工具 

. : 在当前的Directory中进行操作

--: 分隔符，将后面的内容与当前的npm隔开。后面的内容是给vite工具执行的，而不是npm

--template react-ts: vite将执行的内容，创建react内容，-ts表示以TypeScript的形式创建项目



### Step 2. 从Figma创建网站代码

从Figma左侧Sidebar打开Tools，在其中搜索Anima或者Figma to Code，加载插件

Anima和Figma to Code都是基于Figma的内容生成网站代码草案的辅助工具

但其提供的代码草案往往并不完美，需要开发者进一步修改调试



### Step 3. 在VS Code中修改调试网站代码

在工作目录下，创建以下的文件夹和文件

src/
├─ components/
│  ├─ ButtonPrimary.tsx
│  ├─ ButtonPrimary.css
│  ├─ Input.tsx
│  └─ Input.css
│
├─ pages/
│  ├─ Login.tsx
│  └─ Login.css
│
└─ styles/
   └─ styleguide.css

从Figma中复制代码，粘贴到对应的file中在本地进行编辑

tsx是 TypeScript JSX文件，用于构建网页的结构，交互关系和逻辑

css是Cascading Style Sheets（层叠样式表）文件，用于控制网页的视觉样式

简单来说，tsx用于功能，css用于视觉

