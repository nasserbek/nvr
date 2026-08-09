from flask import Flask

from v3.web.routes import register_routes


def create_app(application):

    app = Flask(__name__)

    register_routes(app, application)

    return app
