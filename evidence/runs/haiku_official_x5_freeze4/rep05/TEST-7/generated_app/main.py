from src.application import Application

def main():
    app = Application()
    try:
        app.run()
    finally:
        app.cleanup()

if __name__ == "__main__":
    main()
