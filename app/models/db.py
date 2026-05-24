import os
import sqlite3

def _project_root():
	return os.path.abspath(os.path.join(os.path.dirname(__file__),os.pardir,os.pardir))

DB_PATH = os.path.join(_project_root(),"database","app.db")

def get_connection():
	os.makedirs(os.path.dirname(DB_PATH),exist_ok=True)
	conn = sqlite3.connect(DB_PATH)
	conn.row_factory = sqlite3.Row
	return conn


def init_db():
	with get_connection() as conn:
		conn.execute(
			"""
			CREATE TABLE IF NOT EXISTS user(
				id integer PRIMARY KEY AUTOINCREMENT,
				username TEXT NOT NULL UNIQUE,
				password_hash TEXT NOT NULL,
				salt TEXT NOT NULL,
				role TEXT NOT NULL DEFAULT('user'),
				create_at TEXT NOT NULL DEFAULT(datetime('now'))
				
			)
			"""
		)
		# 如果表已存在，添加role字段（如果不存在）
		try:
			conn.execute("ALTER TABLE user ADD COLUMN role TEXT NOT NULL DEFAULT('user')")
			conn.commit()
		except sqlite3.OperationalError:
			pass  # 字段已存在
		
		# 创建模型服务表
		conn.execute(
			"""
			CREATE TABLE IF NOT EXISTS model_service(
				id integer PRIMARY KEY AUTOINCREMENT,
				name TEXT NOT NULL UNIQUE,
				model TEXT NOT NULL,
				api_key TEXT NOT NULL,
				base_url TEXT NOT NULL,
				max_tokens INTEGER DEFAULT 4096,
				temperature REAL DEFAULT 0.7,
				is_default INTEGER DEFAULT 0,
				token_usage INTEGER DEFAULT 0,
				create_at TEXT NOT NULL DEFAULT(datetime('now')),
				update_at TEXT NOT NULL DEFAULT(datetime('now'))
			)
			"""
		)
		
		conn.execute(
			"""
			CREATE TABLE IF NOT EXISTS scout_source(
				id integer PRIMARY KEY AUTOINCREMENT,
				name TEXT NOT NULL UNIQUE,
				url_pattern TEXT NOT NULL,
				request_method TEXT DEFAULT 'GET',
				headers TEXT,
				enabled INTEGER DEFAULT 1,
				create_at TEXT NOT NULL DEFAULT(datetime('now')),
				update_at TEXT NOT NULL DEFAULT(datetime('now'))
			)
			"""
		)