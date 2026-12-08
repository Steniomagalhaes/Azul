from bottle import Bottle, static_file

app = Bottle()


@app.route("/")
def index():
  return static_file("index.html", root="./static")


@app.route("/static/<filepath:path>")
def server_static(filepath):
  return static_file(filepath, root="./static")


if __name__ == "__main__":
  app.run(host="localhost", port=8080, debug=True, reloader=True)