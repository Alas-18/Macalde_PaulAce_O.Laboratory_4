from flask import Flask, render_template, request

from stack import Stack
from queue import Queue
from infixtopostfix import infix_to_postfix

app = Flask(__name__)


# ---------------------------------------------------------------------------
# Shared data structures for the whole app, kept alive in memory while the server runs.
# ---------------------------------------------------------------------------
st = Stack()
q = Queue()


@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html')


@app.route('/profile', methods=['GET', 'POST'])
def profile():
    return render_template('profile.html')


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


@app.route('/works/infixtopostfix', methods=['GET', 'POST'])
def infixtopostfix():
    result = None
    error = None
    expression = None
    if request.method == 'POST':
        expression = request.form.get('expression', '').strip()
        if expression == '':
            error = 'Please enter an infix expression.'
        else:
            try:
                result = infix_to_postfix(expression)
            except ValueError as e:
                error = str(e)
    return render_template('infixtopostfix.html', result=result, error=error, expression=expression)


@app.route('/works/stack', methods=['GET', 'POST'])
def stack():
    global st
    message = None
    if request.method == 'POST':
        action = request.form.get('action', '')
        data = request.form.get('data', '')

        if action == 'push':
            if data != '':
                st.push(data)
                message = f'Pushed "{data}" onto the stack.'
            else:
                message = 'Please enter a value to push.'

        elif action == 'pop':
            popped = st.pop()
            message = f'Popped "{popped}" off the stack.' if popped is not None else 'The stack is already empty.'

        elif action == 'peek':
            top = st.peek()
            message = f'Top of stack is "{top}".' if top is not None else 'The stack is empty.'

        elif action == 'reset':
            st = Stack()
            message = 'Stack cleared.'

    return render_template('stack.html', values=st.to_list(), message=message)


@app.route('/works/queue', methods=['GET', 'POST'])
def queue():
    global q
    message = None
    if request.method == 'POST':
        action = request.form.get('action', '')
        data = request.form.get('data', '')

        if action == 'enqueue':
            if data != '':
                q.enqueue(data)
                message = f'Enqueued "{data}" into the queue.'
            else:
                message = 'Please enter a value to enqueue.'

        elif action == 'dequeue':
            dequeued = q.dequeue()
            message = f'Dequeued "{dequeued}" from the queue.' if dequeued is not None else 'The queue is already empty.'

        elif action == 'peek':
            front = q.peek()
            message = f'Front of queue is "{front}".' if front is not None else 'The queue is empty.'

        elif action == 'reset':
            q = Queue()
            message = 'Queue cleared.'

    return render_template('queue.html', values=q.to_list(), message=message)


if __name__ == "__main__":
    app.run(debug=True)