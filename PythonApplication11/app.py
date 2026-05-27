from flask import Flask
import views

app = Flask(__name__)


app.add_url_rule("/", view_func=views.index)
app.add_url_rule("/add", view_func=views.add_contact, methods=["GET", "POST"])
app.add_url_rule("/search", view_func=views.search)
app.add_url_rule("/delete/<phone>", view_func=views.delete_contact)


if __name__ == "__main__":
    app.run(debug=True)
