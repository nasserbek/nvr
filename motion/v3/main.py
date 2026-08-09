from v3.app.application import Application


application = None


def main():

    global application

    application = Application()

    application.run()


if __name__ == "__main__":

    main()
