# =================================================================
# File: patient_management.py
# Description: Implements a Patient Management System using BST and Queues
# =================================================================

class Patient:
    """Represents a medical patient with basic demographic and clinical data."""
    def __init__(self, name, age, gender, bloodtype):
        self.name = name
        self.age = age
        self.gender = gender
        self.bloodtype = bloodtype

    def __str__(self):
        return f"{self.name}, {self.age}, {self.gender}, {self.bloodtype}"

    # Comparison operators for BST (organized alphabetically by name)
    def __lt__(self, other):
        return self.name < other.name

    def __gt__(self, other):
        return self.name > other.name

    def __eq__(self, other):
        return self.name == other.name


class Node:
    """A container for the BST that holds a Patient object and pointers to children."""
    def __init__(self, patient):
        self.patient = patient
        self.left = None
        self.right = None


class Queue:
    """Standard FIFO Queue implementation for managing the check-in line."""
    def __init__(self):
        self.line = []

    def enqueue(self, patient):
        """Add a patient to the end of the line."""
        self.line.append(patient)

    def dequeue(self):
        """Remove and return the patient at the front of the line."""
        if len(self.line) == 0:
            return None 
        return self.line.pop(0)

    def is_empty(self):
        """Check if the queue is empty."""
        return len(self.line) == 0

    def show(self):
        """Return a string list of all patients currently in the queue."""
        return [str(q) for q in self.line]


class BST:
    """Binary Search Tree to maintain an ordered database of patients."""
    def __init__(self):
        self.root = None

    # ---------- INSERT ----------
    def insert(self, patient):
        """Insert a new patient into the BST."""
        newnode = Node(patient)
        if self.root is None:
            self.root = newnode
            return
        self._insert_recursive(self.root, newnode)

    def _insert_recursive(self, current, newnode):
        """Recursive helper to find the correct insertion point."""
        if newnode.patient < current.patient:
            if current.left is None:
                current.left = newnode
            else:
                self._insert_recursive(current.left, newnode)
        elif newnode.patient > current.patient:
            if current.right is None:
                current.right = newnode
            else:
                self._insert_recursive(current.right, newnode)

    # ---------- SEARCH ----------
    def search(self, name):
        """Search for a patient by name; returns Patient object or None."""
        return self._search_recursive(self.root, name)

    def _search_recursive(self, current, name):
        """Recursive binary search implementation."""
        if current is None:
            return None
        if name == current.patient.name:
            return current.patient
        if name < current.patient.name:
            return self._search_recursive(current.left, name)
        else:
            return self._search_recursive(current.right, name)

    # ---------- INORDER PRINT ----------
    def inorder_traversal(self):
        """Returns all patients in alphabetical order."""
        result = []
        self.inorder(self.root, result)
        return result

    def inorder(self, current, result):
        """Recursive inorder depth-first traversal."""
        if current:
            self.inorder(current.left, result)
            result.append(str(current.patient))
            self.inorder(current.right, result)


class PatientManagementSystem:
    """High-level controller integrating the Database (BST) and the Line (Queue)."""
    def __init__(self):
        self.database = BST()
        self.line = Queue()

    def addpatient(self, name, age, gender, bloodtype):
        """Registers a patient into the permanent database."""
        patient = Patient(name, age, gender, bloodtype)
        self.database.insert(patient)
        return patient

    def findpatient(self, name):
        """Finds a patient record in the database by name."""
        return self.database.search(name)

    def addtoline(self, patient):
        """Moves a registered patient into the active waiting queue."""
        self.line.enqueue(patient)

    def nextinline(self):
        """Process the next patient in the queue."""
        return self.line.dequeue()

    def showline(self):
        """Display the current waiting list."""
        return self.line.show()

    def showdatabase(self):
        """Display the entire database sorted by name."""
        return self.database.inorder_traversal()