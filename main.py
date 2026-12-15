from pyscript import document

interests = ["💻 Coding", "🚗 Cars", "📚 Literature"]
hobbies = ["🎯 Target Shooting (real firearms)", "📺 Watching HBO Max", "✈️ Traveling"]


def show_list(element_id, items):
    """Add every item in a Python list to an HTML list."""
    html_list = document.getElementById(element_id)
    html_list.innerHTML = ""

    for text in items:
        item = document.createElement("li")
        item.innerText = text
        html_list.appendChild(item)


def toggle_meaning(event):
    """Show or hide the English meaning of the quote."""
    meaning = document.getElementById("meaning")
    button = document.getElementById("quote-button")

    meaning.innerText = "If you want peace, prepare for war."
    meaning.classList.toggle("d-none")

    if meaning.classList.contains("d-none"):
        button.innerText = "SHOW THE MEANING"
    else:
        button.innerText = "HIDE THE MEANING"


show_list("interests", interests)
show_list("hobbies", hobbies)