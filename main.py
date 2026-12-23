from di.container import Container
from web.module.app_module import create_app

def main():
    app = create_app(Container())
    app.run()

if __name__ == '__main__':
    main()
