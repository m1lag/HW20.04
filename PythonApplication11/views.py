from flask import render_template, request, redirect
from models import Contact, load_contacts, save_contacts


def index():
    contacts = load_contacts()
    return render_template("index.html", contacts=contacts)


def add_contact():
    if request.method == "POST":
        name = request.form["name"]
        phone = request.form["phone"]
        email = request.form["email"]

        contacts = load_contacts()
        contacts.append(Contact(name, phone, email))
        save_contacts(contacts)

        return redirect("/")

    return render_template("add_contact.html")


def search():
    query = request.args.get("q", "").lower()
    contacts = load_contacts()

    results = [
        c for c in contacts
        if query in c.name.lower() or query in c.phone
    ]

    return render_template("search.html", results=results, query=query)


def delete_contact(phone):
    contacts = load_contacts()
    contacts = [c for c in contacts if c.phone != phone]
    save_contacts(contacts)
    return redirect("/")
