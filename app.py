from flask import Flask, render_template, request
from linked_list import LinkedList

app = Flask(__name__)

# One shared list for the whole app, kept alive in memory while the server runs.
ll = LinkedList()


@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html')


@app.route('/profile', methods=['GET', 'POST'])
def profile():
    return render_template('profile.html')


@app.route('/profile/personal', methods=['GET', 'POST'])
def profile_personal():
    return render_template('personal.html')


@app.route('/profile/contact', methods=['GET', 'POST'])
@app.route('/contact', methods=['GET', 'POST'])
def profile_contact():
    return render_template('contact.html')


@app.route('/works-list', methods=['GET', 'POST'])
def works_list():
    return render_template('works.html')


@app.route('/works', methods=['GET', 'POST'])
def works():
    result = None
    if request.method == 'POST':
        input_string = request.form.get('inputString', '')
        result = input_string.upper()
    return render_template('touppercase.html', result=result)


@app.route('/works/area/circle', methods=['GET', 'POST'])
def acircle():
    result = None
    error = None
    radius = None
    if request.method == 'POST':
        radius = request.form.get('radius', '').strip()
        if radius == '':
            error = 'Please enter a radius.'
        else:
            try:
                result = 3.14 * float(radius) * float(radius)
            except ValueError:
                error = 'Please enter numbers only.'
    return render_template('circle.html', result=result, error=error, radius=radius)


@app.route('/works/area/triangle', methods=['GET', 'POST'])
def atriangle():
    result = None
    error = None
    base = None
    height = None
    if request.method == 'POST':
        base = request.form.get('base', '').strip()
        height = request.form.get('height', '').strip()

        if base == '' and height == '':
            error = 'Please enter a base and a height.'
        elif base == '':
            error = 'Please enter a base.'
        elif height == '':
            error = 'Please enter a height.'
        else:
            try:
                result = 0.5 * float(base) * float(height)
            except ValueError:
                error = 'Please enter numbers only.'

    return render_template('triangle.html', result=result, error=error, base=base, height=height)


@app.route('/works/linkedlist', methods=['GET', 'POST'])
def linkedlist():
    global ll
    message = None
    if request.method == 'POST':
        action = request.form.get('action', '')
        data = request.form.get('data', '')
        nodedata = request.form.get('nodedata', '')

        if action == 'insert_beginning':
            ll.insert_at_beginning(data)
            message = f'Inserted "{data}" at the beginning.'

        elif action == 'insert_end':
            ll.insert_at_end(data)
            message = f'Inserted "{data}" at the end.'

        elif action == 'remove_beginning':
            removed = ll.remove_beginning()
            message = f'Removed "{removed}" from the beginning.' if removed is not None else 'The list is already empty.'

        elif action == 'remove_end':
            removed = ll.remove_at_end()
            message = f'Removed "{removed}" from the end.' if removed is not None else 'The list is already empty.'

        elif action == 'remove_at':
            removed = ll.remove_at(data)
            message = f'Removed "{removed}".' if removed is not None else f'"{data}" was not found.'

        elif action == 'search':
            found = ll.search(data)
            message = f'"{data}" was found in the list.' if found else f'"{data}" was not found.'

        elif action == 'insert_after':
            ok = ll.insert_after(nodedata, data)
            message = f'Inserted "{data}" after "{nodedata}".' if ok else f'"{nodedata}" was not found.'

        elif action == 'reset':
            ll = LinkedList()
            message = 'List cleared.'

    return render_template('linkedlist.html', values=ll.to_list(), message=message)


if __name__ == "__main__":
    app.run(debug=True)