from flask import Flask, render_template, request

from stack import Stack
from queue import Queue
from infixtopostfix import infix_to_postfix
from sorting import ALGORITHMS
from binarytree import BinaryTree

app = Flask(__name__)


# ---------------------------------------------------------------------------
# Shared data structures for the whole app, kept alive in memory while the server runs.
# ---------------------------------------------------------------------------
st = Stack()
q = Queue()
bt = BinaryTree()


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


@app.route('/works/sorting', methods=['GET', 'POST'])
def sorting():
    result = None
    error = None
    numbers_input = None
    algorithm = 'bubble'
    algorithm_name = None
    steps = None
    original = None

    if request.method == 'POST':
        numbers_input = request.form.get('numbers', '').strip()
        algorithm = request.form.get('algorithm', 'bubble')

        if algorithm not in ALGORITHMS:
            error = 'Please choose a valid sorting algorithm.'
        elif numbers_input == '':
            error = 'Please enter a list of numbers, separated by commas.'
        else:
            try:
                values = [float(x.strip()) for x in numbers_input.split(',') if x.strip() != '']
                if not values:
                    raise ValueError
                values = [int(v) if v.is_integer() else v for v in values]
            except ValueError:
                error = 'Please enter numbers only, separated by commas (e.g. 5, 3, 8, 1).'
            else:
                if len(values) > 30:
                    error = 'Please enter 30 numbers or fewer so the animation stays readable.'
                else:
                    algorithm_name, sort_func = ALGORITHMS[algorithm]
                    result, steps = sort_func(values)
                    original = values

    if algorithm_name is None:
        algorithm_name = ALGORITHMS[algorithm][0]

    return render_template('sorting.html', result=result, error=error,
                            numbers_input=numbers_input, algorithm=algorithm,
                            algorithm_name=algorithm_name, algorithms=ALGORITHMS,
                            steps=steps, original=original)


@app.route('/works/sorting-research', methods=['GET', 'POST'])
def sorting_research():
    return render_template('sortingresearch.html')


def _parse_key(raw):
    """Numbers sort/compare as numbers; anything else stays a string."""
    raw = raw.strip()
    try:
        value = float(raw)
        return int(value) if value.is_integer() else value
    except ValueError:
        return raw


@app.route('/works/binarytree', methods=['GET', 'POST'])
def binarytree():
    global bt
    message = None
    if request.method == 'POST':
        action = request.form.get('action', '')
        data = request.form.get('data', '').strip()

        if action == 'insert':
            if data != '':
                key = _parse_key(data)
                bt.insert(key)
                message = f'Inserted "{key}".'
            else:
                message = 'Please enter a value to insert.'

        elif action == 'search':
            if data != '':
                key = _parse_key(data)
                found = bt.contains(key)
                message = f'"{key}" was found in the tree.' if found else f'"{key}" was not found.'
            else:
                message = 'Please enter a value to search for.'

        elif action == 'delete':
            if data != '':
                key = _parse_key(data)
                if bt.contains(key):
                    bt.delete(key)
                    message = f'Deleted "{key}".'
                else:
                    message = f'"{key}" was not found, nothing deleted.'
            else:
                message = 'Please enter a value to delete.'

        elif action == 'reset':
            bt = BinaryTree()
            message = 'Tree cleared.'

    return render_template('binarytree.html', message=message,
                            levels=bt.levels(), is_empty=bt.is_empty(),
                            postorder=bt.postorder_list(), inorder=bt.inorder_list(),
                            preorder=bt.preorder_list())


if __name__ == "__main__":
    app.run(debug=True)