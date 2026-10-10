from flask import Flask, render_template, request

app = Flask(__name__)


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        if self.head:
            new_node.next = self.head
            self.head = new_node
        else:
            self.head = new_node
            self.tail = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head:
            self.tail.next = new_node
            self.tail = new_node
        else:
            self.tail = new_node
            self.head = new_node

    def search(self, data):
        current_node = self.head
        while current_node:
            if current_node.data == data:
                return True
            current_node = current_node.next
        return False

    def to_list(self):
        values = []
        current_node = self.head
        while current_node:
            values.append(current_node.data)
            current_node = current_node.next
        return values

    def remove_beginning(self):
        if not self.head:
            return None
        removed_node = self.head
        self.head = self.head.next
        if not self.head:
            self.tail = None
        return removed_node.data

    def remove_at_end(self):
        if not self.head:
            return None
        if self.head is self.tail:
            removed_node = self.head
            self.head = None
            self.tail = None
            return removed_node.data
        current_node = self.head
        while current_node.next is not self.tail:
            current_node = current_node.next
        removed_node = self.tail
        current_node.next = None
        self.tail = current_node
        return removed_node.data

    def remove_at(self, data):
        if not self.head:
            return None
        if self.head.data == data:
            return self.remove_beginning()
        previous_node = self.head
        current_node = self.head.next
        while current_node:
            if current_node.data == data:
                previous_node.next = current_node.next
                if current_node is self.tail:
                    self.tail = previous_node
                return current_node.data
            previous_node = current_node
            current_node = current_node.next
        return None

    def insert_after(self, nodedata, data):
        current_node = self.head
        while current_node:
            if current_node.data == nodedata:
                new_node = Node(data)
                new_node.next = current_node.next
                current_node.next = new_node
                if current_node is self.tail:
                    self.tail = new_node
                return True
            current_node = current_node.next
        return False


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    """
    Stack implemented using a singly linked list.
    The head of the list is the TOP of the stack, so push/pop/peek
    are all O(1) -- no traversal needed.
    """

    def __init__(self):
        self.top = None
        self._size = 0

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self._size += 1

    def pop(self):
        if not self.top:
            return None
        popped_node = self.top
        self.top = self.top.next
        self._size -= 1
        return popped_node.data

    def peek(self):
        if not self.top:
            return None
        return self.top.data

    def is_empty(self):
        return self.top is None

    def size(self):
        return self._size

    def to_list(self):
        """Returns values top-to-bottom, e.g. [top, ..., bottom]."""
        values = []
        current_node = self.top
        while current_node:
            values.append(current_node.data)
            current_node = current_node.next
        return values

# Shared data structures for the whole app, kept alive in memory while the server runs.
ll = LinkedList()
st = Stack()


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

if __name__ == "__main__":
    app.run(debug=True)
