"""
URL configuration for AVL project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # 屏蔽对admin的直接访问，只有管理员/特定ip才能访问admin页面。现在会显示404页面
    # path('admin/', admin.site.urls),

    # 隐藏路径+权限检查
    # 在普通登入页面输入Superuser的用户名和密码后，再手动输入设置的隐藏路径才会真正进入到admin页面
    path("secret-portal-9876/", admin.site.urls),


    path("", TemplateView.as_view(template_name='top.html'), name='top'),
    path('account/', include("account.urls")),
    path('anime_log/', include("anime_log.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)