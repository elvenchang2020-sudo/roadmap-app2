# developer note



## Figma

Figma适用于创建mockup的工具

mockup是用于演示完成版应有的样子，但并未实装相应功能和代码的纯视觉Object



## Component

Component是Figma中的元素母版，通过Component可以创建Instance

相当于模板，每次通过模板创造出一个拥有相同样式的新对象

对Component母版的修改，也会反应到所有从该Component创建的Instance

比如创建一个背景色为绿色，无边框矩形的Button母版，那么每次从该母版创建新的Button对象都会拥有相同的绿色背景和矩形形状。如果将母版的颜色变更为红色，那么所有Instance也会变为红色

当然，也可以对创造的Instance进行单独编辑



### 创建方法

创建Component：右键菜单 → Create Component, 或者使用Alt + Ctrl + K

从Component创建Instance： 从左侧Sidebar打开Assets，打开本地资源，选择需要的Component拖动到相应的区域中



## Variant

Variant是Component的状态，虽然并非必须项目，但其存在可以提升用户体验

一个Component可以有多种状态，比如对于一个Button Component

当鼠标悬停于其上时，Button的颜色变深，告诉用户这个Button可以被操作

当用户没满足操作该Button的条件时，Button颜色变灰，告诉用户这个Button当前不可用

Variant是Component的专属功能，如果需要使用Variant，那么即使只有一个对象，也要为其创建Component



### 创建方法

对已存在的Component右键打开菜单，从Main Component的次级菜单中选择Add Variant

对新添加的Variant进行视觉效果和互动方式的编辑

选择Instance，在Property中选择该Instance所处的状态，即决定以哪一种Variant来展示该Instance