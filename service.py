from abc import ABC, abstractmethod

# Abstraction
class ILogger(ABC):
    @abstractmethod
    def log(self, message):
        pass


# Concrete Implementations
class FileLogger(ILogger):
    def log(self, message):
        print(f"Logging to file: {message}")


class DatabaseLogger(ILogger):
    def log(self, message):
        print(f"Logging to database: {message}")


# High-level Module
class Application:
    def __init__(self, logger: ILogger):
        self.logger = logger  # Depends on abstraction, not implementation

    def start(self):
        self.logger.log("Application started")


# Client code (dependency injection)
if __name__ == '__main__':
    # Using FileLogger
    file_logger = FileLogger()
    app = Application(file_logger)
    app.start()

    # Using DatabaseLogger
    db_logger = DatabaseLogger()
    app = Application(db_logger)
    app.start()
