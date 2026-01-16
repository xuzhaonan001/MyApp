pip install flask-migrate
set FLASK_APP=app:create_app
flask run

GRANT USAGE, CREATE ON SCHEMA public TO your_db_user;

flask db init
flask db migrate -m "init user"
flask db upgrade
rm migrations/versions/eafc1cd22a9a_init_tables.py

env.py 中加入所有数据库模型
__init__.py加入数据库模型

