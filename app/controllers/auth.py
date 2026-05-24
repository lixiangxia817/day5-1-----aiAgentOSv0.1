import tornado.web
import json

from app.controllers.base import BaseHandler
from app.models.user import UserRepository

class LoginHandler(BaseHandler):
    def get(self):
        xsrf_token = self.xsrf_token.decode('utf-8')
        self.render("login.html", xsrf_token=xsrf_token)
    
    def post(self):
        username = (self.get_body_argument("username", "") or "").strip()
        password = self.get_body_argument("password", "")
        
        if not username or not password:
            self.set_status(400)
            self.write(json.dumps({"code": 1, "msg": "用户名或密码不能为空"}))
            return
        
        if UserRepository.verify_user(username, password):
            self.set_secure_cookie("username", username)
            self.write(json.dumps({"code": 0, "msg": "登录成功", "url": "/admin"}))
        else:
            self.set_status(401)
            self.write(json.dumps({"code": 1, "msg": "用户名或密码错误"}))

class LogoutHandler(BaseHandler):
    def get(self):
        self.clear_cookie("username")
        self.redirect("/auth/login")