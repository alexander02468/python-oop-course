# -*- coding: utf-8 -*-

"""

Supplemental functions for Week 03

"""



class Stack:
    """
    A simple container class than can contain objects. It can add and remove (from the end) objects. 
    """ 
       
    def __init__(self):
        """
        Initialization of Stack. No arguments are allowed (empty stack only)
        """
        self.top = None
        
    def push(self, data):
        """
        Function that pushes data to the top of the stack.
        """
        # create a new node, the node below will be the current top of the stack
        new_node = Stack.Node(data, node_below=self.top)
        
        # update the top of the stack to reference the new node
        self.top = new_node
    
    def pop(self):
        """
        Function that removes the item on the top of the stack. Does not check if the stack is empty.
        """
        node_to_pop = self.top # temporarily store the top node
        self.top = node_to_pop.node_below # update the top node to the node below the existing one
        return node_to_pop.data # "pop" off the top node, returning it's data
    
    
    class Node:
        """
        A helper node object which holds data and a reference to the node beneath it. Note how we've nested
        it into to the class Stack. This is not necessary, but can indicate to a user that the class Node
        is tightly integrated with class Stack.
        """ 
        def __init__(self, data, node_below):
            self.data = data
            self.node_below = node_below    



class Point:
    """
    class that holds x, y, z data. Should devolve into an np.array when used by a numpy operation.

    """

    def __init__(self, xyz):
        self.x, self.y, self.z = xyz

    def __sub__(self, other):
        return Point([self[0] - other[0], self[1] - other[1], self[2] - other[2]])

    def __add__(self, other):
        return Point([self[0] + other[0], self[1] + other[1], self[2] + other[2]])

    def __mul__(self, other):
        return Point([self[0]*other, self[1]*other, self[2]*other])

    def __getitem__(self, index):
        _tmp_list = [self.x, self.y, self.z]
        return _tmp_list[index]

    def __setitem__(self, index, value):
        _tmp_list = [self.x, self.y, self.z]
        _tmp_list[index] = value
        self.x, self.y, self.z = _tmp_list

    def __truediv__(self, other):
        return Point([self.x / other, self.y / other, self.z / other])

    def __str__(self):
        return 'Point: ' + ' '.join([str(self.x), str(self.y), str(self.z)])
    
