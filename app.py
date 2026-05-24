import tornado.ioloop
import tornado.web
from tornado.httpserver import HTTPServer
import os

from app.models.db import init_db
from app.models.user import UserRepository

# 导入控制器
from app.controllers.auth import LoginHandler, LogoutHandler
from app.controllers.home import AdminHandler, IndexHandler, WelcomeHandler
from app.controllers.user import UserListHandler, UserApiHandler, UserInfoHandler
from app.controllers.model import ModelListHandler, ModelApiHandler, ModelTokenStatsHandler, ModelChatHandler, ModelChatApiHandler
from app.controllers.role import RoleListHandler, RoleApiHandler
from app.controllers.permission import PermissionListHandler, PermissionApiHandler
from app.controllers.function import FunctionListHandler, ModuleListHandler, FunctionApiHandler, ModuleApiHandler
from app.controllers.scout import ScoutListHandler, ScoutApiHandler, ScoutCollectHandler

def make_app():
    return tornado.web.Application(
        [
            # 首页
            (r"/", IndexHandler),
            
            # 认证路由
            (r"/auth/login", LoginHandler),
            (r"/auth/logout", LogoutHandler),
            
            # 后台主页
            (r"/admin", AdminHandler),
            (r"/admin/welcome", WelcomeHandler),
            
            # 用户管理路由
            (r"/admin/users", UserListHandler),
            (r"/api/users", UserApiHandler),
            (r"/api/user/info", UserInfoHandler),
            
            # 角色管理路由
            (r"/admin/roles", RoleListHandler),
            (r"/api/roles", RoleApiHandler),
            
            # 权限管理路由
            (r"/admin/permissions", PermissionListHandler),
            (r"/api/permissions", PermissionApiHandler),
            
            # 功能管理路由
            (r"/admin/functions", FunctionListHandler),
            (r"/admin/modules", ModuleListHandler),
            (r"/api/functions", FunctionApiHandler),
            (r"/api/modules", ModuleApiHandler),
            
            # 模型引擎路由
            (r"/admin/models", ModelListHandler),
            (r"/api/models", ModelApiHandler),
            (r"/api/models/token-stats", ModelTokenStatsHandler),
            (r"/admin/models/chat", ModelChatHandler),
            (r"/api/models/chat", ModelChatApiHandler),
            
            # 瞭望管理路由
            (r"/admin/scout", ScoutListHandler),
            (r"/api/scout", ScoutApiHandler),
            (r"/admin/scout/collect", ScoutCollectHandler),
        ],
        template_path=os.path.join(os.path.dirname(__file__), "app", "templates"),
        static_path=os.path.join(os.path.dirname(__file__), "app", "static"),
        cookie_secret="cnAgentOS-2026-secret-key-change-in-production",
        debug=True,
        xsrf_cookies=True,
        login_url="/auth/login",
    )

def init_admin_user():
    """初始化默认管理员用户"""
    if not UserRepository.get_user_by_username("admin"):
        UserRepository.create_user("admin", "admin888", "admin")
        print("默认管理员用户创建成功: admin/admin888")
    else:
        # 如果admin用户已存在但角色不是admin，更新角色
        user = UserRepository.get_user_by_username("admin")
        if user and user["role"] != "admin":
            UserRepository.update_user(user["id"], role="admin")
            print("已更新admin用户角色为超级管理员")

if __name__ == "__main__":
    init_db()
    init_admin_user()
    
    app = make_app()
    server = HTTPServer(app)
    server.bind(10086)
    server.start()
    print("====== Server 启动成功 ====== 端口：10086 =======", flush=True)
    tornado.ioloop.IOLoop.current().start()
