import tornado.ioloop
import tornado.web
import json
from functional import calculate  # Импорт функции

class CalculatorHandler(tornado.web.RequestHandler):
    def post(self):
        try:
            data = json.loads(self.request.body)
            num1 = float(data["num1"])
            num2 = float(data["num2"])
            operation = data["operation"]
            
            # Используем функцию из functional.py
            result = calculate(num1, num2, operation)

            self.write({"result": result})
        except (KeyError, ValueError) as e:
            self.set_status(400)
            self.write({"error": str(e)})

def make_app():
    return tornado.web.Application([
        (r"/calculate", CalculatorHandler),
    ])

if __name__ == "__main__":
    app = make_app()
    app.listen(8000)  # Сервер слушает порт 8000
    print("Калькулятор запущен на http://127.0.0.1:8000")
    tornado.ioloop.IOLoop.current().start()
